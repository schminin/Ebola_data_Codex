use strict;
use warnings;
use utf8;
use JSON::PP qw(decode_json encode_json);
use Scalar::Util qw(refaddr);

my $root = '/work/data/spread-summaries';
my $summary_path = "$root/spread_summary.json";
my $screened_path = "$root/screened_reports.json";
sub read_json { my ($p) = @_; open my $fh, '<:raw', $p or die "$p: $!"; local $/; return decode_json(<$fh>); }
my $summary = read_json($summary_path);
my $screened = read_json($screened_path);
my (@history_appended, $added_sources, %revised);

sub find_record {
  my ($loc, $level, $country, $province, $active) = @_;
  my @m = grep {
    $_->{location} eq $loc && $_->{location_level} eq $level && $_->{country} eq $country &&
    (($_->{province}//'') eq ($province//'')) && (!$active || ($_->{status}//'') eq 'active')
  } @$summary;
  die "Expected one record for $loc/$level/$country/" . ($province//'') . ", got " . scalar(@m) . "\n" unless @m == 1;
  return $m[0];
}
sub has_text { my ($s, $needle) = @_; return index($s, $needle) >= 0; }
sub add_history {
  my ($r, $source, $date, $file) = @_;
  return if grep { defined($_->{file_name}) && $_->{file_name} eq $file } @{$r->{report_history}};
  push @{$r->{report_history}}, { source => $source, date_report => $date, file_name => $file };
  push @history_appended, "$r->{location}:$file";
}
sub update {
  my ($r, $source, $date, $file, $last, $sentence, $source_only) = @_;
  my $changed = 0;
  unless (grep { $_ eq $source } @{$r->{source}}) { push @{$r->{source}}, $source; $added_sources++; $changed = 1; }
  if (defined($last) && (!defined($r->{last_confirmed_case_date}) || $last gt $r->{last_confirmed_case_date})) { $r->{last_confirmed_case_date} = $last; $changed = 1; }
  if (defined($last) && (!defined($r->{status}) || $r->{status} ne 'active')) { $r->{status} = 'active'; $changed = 1; }
  if (defined($sentence) && !has_text($r->{spread_description}, $sentence)) { $r->{spread_description} .= " $sentence"; $changed = 1; }
  if ($changed) { add_history($r, $source, $date, $file); $revised{refaddr($r)} = 1 unless $source_only; }
}

update(find_record('Viadana','health_zone','DRC','Bas-Uélé',0), 'AfricaCDC', '2026-08-19', '2026-08-18_bundibugyo_sitrep.pdf', undef, "Africa CDC's Executive Situation Brief No. 93 (reporting date 18 August 2026; published 19 August) independently reports Viadana in Bas-Uélé as newly affected in the preceding 24 hours, without a more precise case date or pathway.", 1);

my @day23 = (
 ['DRC','country','DRC',undef,70,'DRC'], ['Ituri','province','DRC','Ituri',48,'Ituri Province'], ['North Kivu','province','DRC','North Kivu',14,'North Kivu Province'], ['Haut-Uélé','province','DRC','Haut-Uélé',8,'Haut-Uélé Province'],
 ['Kilo','health_zone','DRC','Ituri',1,'Kilo health zone, Ituri Province'], ['Lolwa','health_zone','DRC','Ituri',1,'Lolwa health zone, Ituri Province'], ['Mangala','health_zone','DRC','Ituri',6,'Mangala health zone, Ituri Province'], ['Mongbwalu','health_zone','DRC','Ituri',2,'Mongbwalu health zone, Ituri Province'], ['Nia-Nia','health_zone','DRC','Ituri',2,'Nia-Nia health zone, Ituri Province'], ['Nizi','health_zone','DRC','Ituri',3,'Nizi health zone, Ituri Province'], ['Rwampara','health_zone','DRC','Ituri',11,'Rwampara health zone, Ituri Province'], ['Tchomia','health_zone','DRC','Ituri',1,'Tchomia health zone, Ituri Province'],
 ['Beni','health_zone','DRC','North Kivu',3,'Beni health zone, North Kivu Province'], ['Kalunguta','health_zone','DRC','North Kivu',2,'Kalunguta health zone, North Kivu Province'], ['Musienene','health_zone','DRC','North Kivu',2,'Musienene health zone, North Kivu Province'], ['Boma Mangbetu','health_zone','DRC','Haut-Uélé',2,'Boma Mangbetu health zone, Haut-Uélé Province'], ['Isiro','health_zone','DRC','Haut-Uélé',1,'Isiro health zone, Haut-Uélé Province'], ['Wamba','health_zone','DRC','Haut-Uélé',5,'Wamba health zone, Haut-Uélé Province']
);
for my $x (@day23) { my ($l,$lev,$c,$p,$n,$label)=@$x; my $r=find_record($l,$lev,$c,$p,$l eq 'Kalunguta'); my $word=$n==1?'case':'cases'; update($r,'INSP','2026-08-24','2026-08-23_INSP_report.pdf','2026-08-23',"INSP situation report N°101, for the reporting day of 23 August 2026, reports $n new confirmed Ebola $word in $label; its most recent confirmed case date advances to 23 August 2026 and the outbreak remains active.",0); }

my @day24 = (
 ['DRC','country','DRC',undef,72,'DRC'], ['Ituri','province','DRC','Ituri',61,'Ituri Province'], ['North Kivu','province','DRC','North Kivu',7,'North Kivu Province'], ['Haut-Uélé','province','DRC','Haut-Uélé',3,'Haut-Uélé Province'], ['Bas-Uélé','province','DRC','Bas-Uélé',1,'Bas-Uélé Province'],
 ['Bambu','health_zone','DRC','Ituri',12,'Bambu health zone, Ituri Province'], ['Boga','health_zone','DRC','Ituri',1,'Boga health zone, Ituri Province'], ['Bunia','health_zone','DRC','Ituri',14,'Bunia health zone, Ituri Province'], ['Komanda','health_zone','DRC','Ituri',2,'Komanda health zone, Ituri Province'], ['Lita','health_zone','DRC','Ituri',7,'Lita health zone, Ituri Province'], ['Mangala','health_zone','DRC','Ituri',6,'Mangala health zone, Ituri Province'], ['Mongbwalu','health_zone','DRC','Ituri',1,'Mongbwalu health zone, Ituri Province'], ['Nizi','health_zone','DRC','Ituri',10,'Nizi health zone, Ituri Province'], ['Nyankunde','health_zone','DRC','Ituri',1,'Nyankunde health zone, Ituri Province'], ['Rwampara','health_zone','DRC','Ituri',7,'Rwampara health zone, Ituri Province'], ['Tchomia','health_zone','DRC','Ituri',2,'Tchomia health zone, Ituri Province'],
 ['Beni','health_zone','DRC','North Kivu',1,'Beni health zone, North Kivu Province'], ['Butembo','health_zone','DRC','North Kivu',2,'Butembo health zone, North Kivu Province'], ['Katwa','health_zone','DRC','North Kivu',3,'Katwa health zone, North Kivu Province'], ['Oicha','health_zone','DRC','North Kivu',1,'Oicha health zone, North Kivu Province'], ['Isiro','health_zone','DRC','Haut-Uélé',2,'Isiro health zone, Haut-Uélé Province'], ['Wamba','health_zone','DRC','Haut-Uélé',1,'Wamba health zone, Haut-Uélé Province']
);
for my $x (@day24) { my ($l,$lev,$c,$p,$n,$label)=@$x; my $r=find_record($l,$lev,$c,$p,0); my $word=$n==1?'case':'cases'; update($r,'INSP','2026-08-25','2026-08-24_INSP_report.pdf','2026-08-24',"INSP situation report N°102, for the reporting day of 24 August 2026, reports $n new confirmed Ebola $word in $label; its most recent confirmed case date advances to 24 August 2026 and the outbreak remains active.",0); }

push @$summary, {
 source => ['INSP'], report_history => [{source=>'INSP',date_report=>'2026-08-25',file_name=>'2026-08-24_INSP_report.pdf'}], location=>'Ganga', location_level=>'health_zone', country=>'DRC', province=>'Bas-Uélé', first_case_date=>'2026-08-24', last_confirmed_case_date=>'2026-08-24', status=>'active', spread_pathway=>undef,
 spread_description => "Newly affected health zone in Bas-Uélé Province, DRC. INSP's situation report N°102, for the reporting day of 24 August 2026, states that Ganga was affected in the preceding 24 hours and records 1 new confirmed Ebola case there, making it the third affected health zone of Bas-Uélé and the 58th affected health zone across DRC's six affected provinces. The report gives no onset or confirmation date beyond the reporting day and does not state how the disease reached Ganga; 24 August 2026 is therefore recorded as both its first and most recent confirmed case date, and the outbreak is active."
};

for my $x (
 ['AfricaCDC','2026-08-26','2026-08-17_bundibugyo_sitrep.pdf'], ['AfricaCDC','2026-08-26','2026-08-18_bundibugyo_sitrep.pdf'], ['AfricaCDC','2026-08-26','2026-08-19_bundibugyo_sitrep.pdf'], ['AfricaCDC','2026-08-26','2026-08-20_bundibugyo_sitrep.pdf'], ['INSP','2026-08-26','2026-08-23_INSP_report.pdf'], ['INSP','2026-08-26','2026-08-24_INSP_report.pdf']
) { die "Already screened: $x->[2]\n" if grep { $_->{file_name} eq $x->[2] } @$screened; push @$screened, {source=>$x->[0],date_of_screening=>$x->[1],file_name=>$x->[2]}; }

sub atomic_json { my ($p,$v)=@_; my $t="$p.tmp-$$"; open my $fh,'>:raw',$t or die "$t: $!"; print $fh JSON::PP->new->utf8->pretty->canonical(0)->encode($v),"\n"; close $fh or die "$t: $!"; rename $t,$p or die "$t -> $p: $!"; }
atomic_json($summary_path,$summary); atomic_json($screened_path,$screened);
print encode_json({new_entries=>1,added_sources=>$added_sources,revised_entries=>scalar(keys %revised),histories_appended=>scalar(@history_appended),summary_length=>scalar(@$summary),screened_length=>scalar(@$screened)}),"\n";
