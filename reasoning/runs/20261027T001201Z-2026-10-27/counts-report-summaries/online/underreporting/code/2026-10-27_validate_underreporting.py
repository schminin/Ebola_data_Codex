"""Validate persisted CSV, exact transforms within rounding, and beta integration."""
import csv
import json
import math
import sys
from pathlib import Path

def integral(x,a,b,n=12000):
    # Composite Simpson integration is independent of the generator's CDF.
    norm=math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)
    def f(t):
        if t in (0.0,1.0): return 0.0
        return math.exp(norm+(a-1)*math.log(t)+(b-1)*math.log1p(-t))
    h=x/n
    return h/3*(f(0)+f(x)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,n)))

def main():
    path,auditpath=map(Path,sys.argv[1:])
    audit=json.loads(auditpath.read_text())
    labels=[f'lo{x}' for x in range(90,0,-10)]+['median']+[f'hi{x}' for x in range(10,100,10)]
    header=['forecast_date','anchor_date','country','metric','quantity']+labels
    with path.open() as f:
        reader=csv.DictReader(f); assert reader.fieldnames==header
        rows=list(reader)
    assert len(rows)==6
    expected={(m,q) for m in ['cases','deaths'] for q in ['reporting_rate','underreporting_rate','underreporting_factor']}
    assert {(r['metric'],r['quantity']) for r in rows}==expected
    indexed={(r['metric'],r['quantity']):r for r in rows}
    for row in rows:
        assert row['forecast_date']==audit['forecast_date']
        assert row['anchor_date']==audit['anchor_date']
        assert row['country']=='DRC'
        q=row['quantity']; places=2 if q=='underreporting_factor' else 3
        nums=[float(row[k]) for k in labels]
        assert nums==sorted(nums)
        assert all((0<x<=1 if q=='reporting_rate' else 0<=x<1 if q=='underreporting_rate' else x>=1) for x in nums)
        raw=audit['distributions'][row['metric']]['values'][q]
        for k,x in zip(labels,raw): assert row[k]==f'{x:.{places}f}'
    max_error=0.0
    for metric in ['cases','deaths']:
        dist=audit['distributions'][metric]
        for i,k in enumerate(labels):
            r=dist['values']['reporting_rate'][i]
            err=abs(integral(r,dist['alpha'],dist['beta'])-(i+1)/20)
            max_error=max(max_error,err)
            assert err<1e-8,(metric,k,err)
            reverse=labels[18-i]
            u=dist['values']['underreporting_rate'][18-i]
            f=dist['values']['underreporting_factor'][18-i]
            assert abs(u-(1-r))<1e-12 and abs(f-1/r)<1e-12
            # A shared full-precision rate must lie within all three printed
            # rounding cells, including reversed percentile labels.
            rp=float(indexed[metric,'reporting_rate'][k])
            up=float(indexed[metric,'underreporting_rate'][reverse])
            fp=float(indexed[metric,'underreporting_factor'][reverse])
            lower=max(rp-.0005,1-(up+.0005),1/(fp+.005))
            upper=min(rp+.0005,1-(up-.0005),1/(fp-.005))
            assert lower-1e-12<=r<=upper+1e-12
    audit['validation']={'status':'PASS','rows':6,'columns':24,'numeric_values':114,
                         'domains':'PASS','quantile_order':'PASS','exact_header':'PASS',
                         'all_metric_quantity_pairs':'PASS','all_values_match_audit':'PASS',
                         'median_and_all_bounds_transform_rounding_cells':'PASS',
                         'independent_beta_integration_max_absolute_error':max_error}
    auditpath.write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit['validation'],indent=2))

if __name__=='__main__':main()
