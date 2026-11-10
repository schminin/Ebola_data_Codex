"""Independent standard-library audit of schema, beta quantiles and rounded transforms."""
import csv
import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]


def integrated_beta_cdf(x,a,b):
    # Composite Simpson integration is independent of the generator's continued fraction.
    n=12000
    step=x/n
    norm=math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)
    def f(t):
        if t==0 or t==1: return 0.
        return math.exp(norm+(a-1)*math.log(t)+(b-1)*math.log1p(-t))
    total=f(0)+f(x)
    for i in range(1,n): total+=(4 if i%2 else 2)*f(i*step)
    return total*step/3


def main():
    path=Path(sys.argv[1])
    if not path.is_absolute(): path=ROOT/path
    audit=json.loads(path.read_text())
    columns=['forecast_date','anchor_date','country','metric','quantity']+[f'lo{i}' for i in range(90,0,-10)]+['median']+[f'hi{i}' for i in range(10,100,10)]
    with (ROOT/audit['csv_path']).open() as fh:
        reader=csv.DictReader(fh)
        assert reader.fieldnames==columns
        rows=list(reader)
    assert len(rows)==6
    indexed={(r['metric'],r['quantity']):r for r in rows}
    assert set(indexed)=={(m,q) for m in ['cases','deaths'] for q in ['reporting_rate','underreporting_rate','underreporting_factor']}
    for file,digest in audit['input_sha256'].items():
        assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==digest,file
    series=list(csv.DictReader((ROOT/'data/processed/DRC_numerical_data_daily.csv').open()))
    series=sorted([r for r in series if r['nom']=='DRC' and r['date']<=audit['cutoff'][:10]],key=lambda r:r['date'])
    anchor=max(r['date'] for r in series if r['national_cumulative_confirmed_cases'] or r['national_cumulative_confirmed_deaths'])
    assert anchor==audit['anchor_date']
    max_integration_error=0.
    for m in ['cases','deaths']:
        field=f'national_cumulative_confirmed_{m}'
        last=[r for r in series if r['date']<=anchor and r[field]][-1]
        assert int(last[field])==audit['anchors'][m]
        dist=audit['distributions'][m]
        base=dist['quantiles']['reporting_rate']
        for p,q in zip(audit['probabilities'],base):
            error=abs(integrated_beta_cdf(q,dist['alpha'],dist['beta'])-p)
            max_integration_error=max(max_integration_error,error)
            assert error<2e-7,(m,p,error)
        for quantity in ['reporting_rate','underreporting_rate','underreporting_factor']:
            row=indexed[(m,quantity)]
            assert (row['forecast_date'],row['anchor_date'],row['country'])==(audit['forecast_date'],anchor,'DRC')
            prec=2 if quantity=='underreporting_factor' else 3
            wanted=base if quantity=='reporting_rate' else [1-q for q in base[::-1]] if quantity=='underreporting_rate' else [1/q for q in base[::-1]]
            assert all(abs(x-y)<1e-12 for x,y in zip(wanted,dist['quantiles'][quantity]))
            vals=[float(row[k]) for k in columns[5:]]
            assert all(vals[i]<=vals[i+1] for i in range(18))
            assert all((0<x<=1 if quantity=='reporting_rate' else 0<=x<1 if quantity=='underreporting_rate' else x>=1) for x in vals)
            for k,x in zip(columns[5:],wanted): assert row[k]==f'{x:.{prec}f}',(m,quantity,k)
        # Rounded reported rate determines a rounding interval; reciprocal and complement
        # must intersect the corresponding rounded output cell's interval.
        rr=[float(indexed[(m,'reporting_rate')][k]) for k in columns[5:]]
        for i,k in enumerate(columns[5:]):
            r=rr[18-i]; low=max(1e-15,r-.0005); high=min(1.,r+.0005)
            u=float(indexed[(m,'underreporting_rate')][k]); factor=float(indexed[(m,'underreporting_factor')][k])
            assert max(1-high,u-.0005)<=min(1-low,u+.0005)+1e-12
            assert max(1/high,factor-.005)<=min(1/low,factor+.005)+1e-12
    result={'passed':True,'rows':len(rows),'columns':len(columns),'numeric_values_checked':114,'max_independent_beta_cdf_error':max_integration_error,'checks':['exact header','country/date/anchor','six unique rows','all domains','all quantile orderings','all formatted quantiles','all median/bound transforms within rounding','independent beta integration','input hashes']}
    output=path.with_name(path.stem.replace('audit','validation')+'.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__': main()
