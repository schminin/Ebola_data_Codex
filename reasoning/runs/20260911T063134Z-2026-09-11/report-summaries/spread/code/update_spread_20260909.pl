use strict;
use warnings;
use utf8;
use JSON::PP;
use File::Basename qw(dirname);

my $root = '/work';
my $summary_path = "$root/data/spread-summaries/spread_summary.json";
my $screened_path = "$root/data/spread-summaries/screened_reports.json";
my $file_name = '2026-09-09_INSP_report.pdf';
my $report_history = { source => 'INSP', date_report => '2026-09-10', file_name => $file_name };

my @updates = (
  ['DRC', 'country', undef, 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 99 new confirmed Ebola cases nationally during the preceding 24 hours (47 in Ituri, 46 in North Kivu and 6 in Haut-Uélé). No new health zone was affected; the national outbreak remains active.'],
  ['Ituri', 'province', 'Ituri', 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 47 new confirmed Ebola cases in Ituri Province during the preceding 24 hours. Transmission remains active.'],
  ['North Kivu', 'province', 'North Kivu', 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 46 new confirmed Ebola cases in North Kivu Province during the preceding 24 hours. Transmission remains active.'],
  ['Haut-Uélé', 'province', 'Haut-Uélé', 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 6 new confirmed Ebola cases in Haut-Uélé Province during the preceding 24 hours. Transmission remains active.'],
);

my @health_zone_updates = (
  ['Bambu', 'Ituri', 1], ['Bunia', 'Ituri', 5], ['Damas', 'Ituri', 1],
  ['Komanda', 'Ituri', 5], ['Lita', 'Ituri', 4], ['Lolwa', 'Ituri', 6],
  ['Mangala', 'Ituri', 12], ['Mongbwalu', 'Ituri', 4], ['Nia-Nia', 'Ituri', 1],
  ['Nizi', 'Ituri', 3], ['Rwampara', 'Ituri', 5],
  ['Beni', 'North Kivu', 10], ['Biena', 'North Kivu', 1], ['Butembo', 'North Kivu', 3],
  ['Kalunguta', 'North Kivu', 3], ['Katwa', 'North Kivu', 9], ['Kyondo', 'North Kivu', 1],
  ['Lubero', 'North Kivu', 3], ['Mabalako', 'North Kivu', 8], ['Musienene', 'North Kivu', 2],
  ['Mutwanga', 'North Kivu', 1], ['Oicha', 'North Kivu', 1], ['Vuhovi', 'North Kivu', 4],
  ['Pawa', 'Haut-Uélé', 6],
);
for my $item (@health_zone_updates) {
  my ($location, $province, $cases) = @$item;
  my $plural = $cases == 1 ? '' : 's';
  push @updates, [
    $location, 'health_zone', $province,
    "INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, records $cases new confirmed Ebola case$plural in this health zone during the preceding 24 hours. Its most recent confirmed case date advances to 2026-09-09; the outbreak remains active.",
  ];
}

sub read_array {
  my ($path) = @_;
  open my $fh, '<:raw', $path or die "Cannot read $path: $!\n";
  local $/;
  my $text = <$fh>;
  close $fh or die "Cannot close $path: $!\n";
  my $value = decode_json($text);
  die "$path must contain a JSON array\n" unless ref($value) eq 'ARRAY';
  return $value;
}

sub write_temp {
  my ($path, $value) = @_;
  my $temp = "$path.tmp-$$";
  my $json = JSON::PP->new->ascii(0)->utf8(1)->pretty(1)->canonical(0);
  open my $fh, '>:raw', $temp or die "Cannot write $temp: $!\n";
  print {$fh} $json->encode($value), "\n" or die "Cannot write $temp: $!\n";
  close $fh or die "Cannot close $temp: $!\n";
  return $temp;
}

my $summary = read_array($summary_path);
my $screened = read_array($screened_path);
die "$file_name is already present in the screening log\n" if grep { defined($_->{file_name}) && $_->{file_name} eq $file_name } @$screened;

my ($revised, $source_added, $history_appended) = (0, 0, 0);
for my $update (@updates) {
  my ($location, $level, $province, $description) = @$update;
  my @matches = grep {
    $_->{location} eq $location && $_->{location_level} eq $level && $_->{country} eq 'DRC'
      && ((!defined($_->{province}) && !defined($province)) || (defined($_->{province}) && defined($province) && $_->{province} eq $province))
  } @$summary;
  if (@matches > 1) {
    my @active_matches = grep { defined($_->{status}) && $_->{status} eq 'active' } @matches;
    @matches = @active_matches if @active_matches == 1;
  }
  die "Expected one matching entry for $location ($level); found " . scalar(@matches) . "\n" unless @matches == 1;
  my $entry = $matches[0];
  die "Invalid source array for $location\n" unless ref($entry->{source}) eq 'ARRAY';
  if (!grep { $_ eq 'INSP' } @{$entry->{source}}) {
    push @{$entry->{source}}, 'INSP';
    $source_added++;
  }
  if (!defined($entry->{last_confirmed_case_date}) || $entry->{last_confirmed_case_date} lt '2026-09-09') {
    $entry->{last_confirmed_case_date} = '2026-09-09';
  }
  $entry->{status} = 'active';
  if (index($entry->{spread_description}, $description) == -1) {
    $entry->{spread_description} .= " $description";
  }
  die "Invalid report_history array for $location\n" unless ref($entry->{report_history}) eq 'ARRAY';
  if (!grep { defined($_->{file_name}) && $_->{file_name} eq $file_name } @{$entry->{report_history}}) {
    push @{$entry->{report_history}}, { %$report_history };
    $history_appended++;
  }
  $revised++;
}

push @$screened, { source => 'INSP', date_of_screening => '2026-09-11', file_name => $file_name };
my $summary_temp = write_temp($summary_path, $summary);
my $screened_temp = write_temp($screened_path, $screened);
rename $summary_temp, $summary_path or die "Cannot replace $summary_path: $!\n";
rename $screened_temp, $screened_path or die "Cannot replace $screened_path: $!\n";
print encode_json({ revised => $revised, source_added => $source_added, history_appended => $history_appended, screened => 1 }), "\n";
