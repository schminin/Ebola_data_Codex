use strict;
use warnings;
use utf8;
use JSON::PP;
use File::Basename qw(dirname basename);

my $base = '/work/data/spread-summaries';
my $summary_path = "$base/spread_summary.json";
my $screened_path = "$base/screened_reports.json";
my $file_name = '2026-08-25_INSP_report.pdf';
my $report_history = { source => 'INSP', date_report => '2026-08-26', file_name => $file_name };
my $screening_record = { source => 'INSP', date_of_screening => '2026-08-28', file_name => $file_name };
my $json = JSON::PP->new->utf8->canonical(0)->pretty(1);

sub read_array {
  my ($file) = @_;
  open my $fh, '<:raw', $file or die "Cannot read $file: $!\n";
  local $/;
  my $text = <$fh>;
  close $fh or die "Cannot close $file: $!\n";
  my $data = $json->decode($text);
  die "$file must contain a JSON array\n" unless ref($data) eq 'ARRAY';
  return $data;
}
sub write_atomic {
  my ($file, $data) = @_;
  my $tmp = dirname($file) . '/.' . basename($file) . '.' . $$ . '.tmp';
  open my $fh, '>:raw', $tmp or die "Cannot write $tmp: $!\n";
  print {$fh} $json->encode($data) or die "Cannot write $tmp: $!\n";
  close $fh or die "Cannot close $tmp: $!\n";
  rename $tmp, $file or die "Cannot rename $tmp to $file: $!\n";
}

my $summary = read_array($summary_path);
my $screened = read_array($screened_path);
die "$file_name is already screened\n" if grep { defined $_->{file_name} && $_->{file_name} eq $file_name } @$screened;

my @targets = (
  ['DRC', 'country', 'DRC', undef],
  ['Ituri', 'province', 'DRC', 'Ituri'],
  ['North Kivu', 'province', 'DRC', 'North Kivu'],
  ['Haut-Uélé', 'province', 'DRC', 'Haut-Uélé'],
  ['Bambu', 'health_zone', 'DRC', 'Ituri'],
  ['Bunia', 'health_zone', 'DRC', 'Ituri'],
  ['Lolwa', 'health_zone', 'DRC', 'Ituri'],
  ['Mambasa', 'health_zone', 'DRC', 'Ituri'],
  ['Mongbwalu', 'health_zone', 'DRC', 'Ituri'],
  ['Nia-Nia', 'health_zone', 'DRC', 'Ituri'],
  ['Nizi', 'health_zone', 'DRC', 'Ituri'],
  ['Nyankunde', 'health_zone', 'DRC', 'Ituri'],
  ['Rwampara', 'health_zone', 'DRC', 'Ituri'],
  ['Butembo', 'health_zone', 'DRC', 'North Kivu'],
  ['Kalunguta', 'health_zone', 'DRC', 'North Kivu'],
  ['Katwa', 'health_zone', 'DRC', 'North Kivu'],
  ['Musienene', 'health_zone', 'DRC', 'North Kivu'],
  ['Isiro', 'health_zone', 'DRC', 'Haut-Uélé'],
  ['Wamba', 'health_zone', 'DRC', 'Haut-Uélé']
);

my ($revised, $histories) = (0, 0);
for my $target (@targets) {
  my ($location, $level, $country, $province) = @$target;
  my @matches = grep {
    $_->{location} eq $location && $_->{location_level} eq $level && $_->{country} eq $country &&
    ((!defined $_->{province} && !defined $province) || (defined $_->{province} && defined $province && $_->{province} eq $province))
  } @$summary;
  die "No existing entry for $location ($level)\n" unless @matches;
  my $entry = $matches[-1];
  for my $candidate (reverse @matches) {
    if (!defined $candidate->{status} || $candidate->{status} ne 'ended') { $entry = $candidate; last; }
  }
  if (!defined $entry->{last_confirmed_case_date} || $entry->{last_confirmed_case_date} lt '2026-08-25') {
    $entry->{last_confirmed_case_date} = '2026-08-25';
    $entry->{status} = 'active';
    $revised++;
    $entry->{source} = [] unless ref($entry->{source}) eq 'ARRAY';
    push @{$entry->{source}}, 'INSP' unless grep { $_ eq 'INSP' } @{$entry->{source}};
    $entry->{report_history} = [] unless ref($entry->{report_history}) eq 'ARRAY';
    unless (grep { defined $_->{file_name} && $_->{file_name} eq $file_name } @{$entry->{report_history}}) {
      push @{$entry->{report_history}}, { %$report_history };
      $histories++;
    }
  }
}
die "Expected " . scalar(@targets) . " revisions and histories; got $revised and $histories\n" unless $revised == @targets && $histories == @targets;
push @$screened, $screening_record;
write_atomic($summary_path, $summary);
write_atomic($screened_path, $screened);
print "{\"revised\":$revised,\"histories\":$histories,\"screened\":1}\n";
