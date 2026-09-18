use strict;
use warnings;
use utf8;
use JSON::PP;
use File::Copy qw(move);

my $root = '/work/data/spread-summaries';
my $summary_path = "$root/spread_summary.json";
my $screened_path = "$root/screened_reports.json";
my $json = JSON::PP->new;

sub read_array {
  my ($file) = @_;
  open my $fh, '<:encoding(UTF-8)', $file or die "Cannot read $file: $!";
  local $/;
  my $value = $json->decode(<$fh>);
  close $fh;
  die "$file is not a JSON array\n" unless ref $value eq 'ARRAY';
  return $value;
}
sub atomic_write {
  my ($file, $value) = @_;
  my $temporary = "$file.tmp-$$";
  open my $fh, '>:encoding(UTF-8)', $temporary or die "Cannot write $temporary: $!";
  print $fh JSON::PP->new->canonical->pretty->encode($value) or die "Cannot write $temporary: $!";
  close $fh or die "Cannot close $temporary: $!";
  move($temporary, $file) or die "Cannot replace $file: $!";
}
sub set_size { my %seen; $seen{$_} = 1 for @_; return scalar keys %seen; }

my $summary = read_array($summary_path);
my $screened = read_array($screened_path);
my @files = (
  ['AfroWHO', undef, '2026-09-06_afro_who_reports.pdf'],
  ['INSP', '2026-09-08', '2026-09-07_INSP_report.pdf'],
  ['INSP', '2026-09-09', '2026-09-08_INSP_report.pdf'],
);
my %screened_names = map { $_->{file_name} => 1 } @$screened;
for my $file (@files) { die "Already screened: $file->[2]\n" if $screened_names{$file->[2]}; }

my (%revised, %source_added);
my $histories_appended = 0;
sub entry_key { my ($e) = @_; return join('|', $e->{location}, $e->{location_level}, $e->{country}, ($e->{province} // '')); }
sub find_active {
  my ($location, $province) = @_;
  my @matches = grep {
    $_->{location} eq $location && $_->{location_level} eq 'health_zone' && $_->{country} eq 'DRC' &&
    ($_->{province} // '') eq $province && ($_->{status} // '') ne 'ended'
  } @$summary;
  die "Expected one non-ended record for $location, $province; found " . scalar(@matches) . "\n" unless @matches == 1;
  return $matches[0];
}
sub add_history {
  my ($entry, $source, $date_report, $file) = @_;
  $entry->{report_history} //= [];
  my $has_file = grep { defined $_->{file_name} && $_->{file_name} eq $file } @{$entry->{report_history}};
  if (!$has_file) {
    push @{$entry->{report_history}}, { source => $source, date_report => $date_report, file_name => $file };
    $histories_appended++;
  }
}
sub update_case {
  my ($location, $province, $date, $count, $report_date, $file, $number) = @_;
  my $entry = find_active($location, $province);
  die "Refusing to move $location last-case date backwards\n" if defined($entry->{last_confirmed_case_date}) && $entry->{last_confirmed_case_date} gt $date;
  $entry->{last_confirmed_case_date} = $date;
  $entry->{status} = 'active';
  my $plural = $count == 1 ? 'case' : 'cases';
  $entry->{spread_description} .= " INSP Situation Report No. $number records $count new confirmed Ebola $plural in this health zone on $date; the most recent confirmed case date advances to $date and the outbreak remains active.";
  add_history($entry, 'INSP', $report_date, $file);
  $revised{entry_key($entry)} = 1;
}

my @sep7 = (
  ['Bunia','Ituri',14], ['Komanda','Ituri',4], ['Lita','Ituri',3], ['Mandima','Ituri',1], ['Mangala','Ituri',5], ['Mongbwalu','Ituri',4], ['Nia-Nia','Ituri',1], ['Nizi','Ituri',2], ['Rwampara','Ituri',5], ['Tchomia','Ituri',2],
  ['Beni','North Kivu',5], ['Butembo','North Kivu',3], ['Katwa','North Kivu',11], ['Manguredjipa','North Kivu',1], ['Musienene','North Kivu',6], ['Vuhovi','North Kivu',1], ['Pawa','Haut-Uélé',3],
);
for my $row (@sep7) { update_case($row->[0], $row->[1], '2026-09-07', $row->[2], '2026-09-08', '2026-09-07_INSP_report.pdf', 116); }

my @sep8 = (
  ['Bunia','Ituri',21], ['Damas','Ituri',2], ['Komanda','Ituri',1], ['Lita','Ituri',2], ['Mandima','Ituri',2], ['Mangala','Ituri',2], ['Mongbwalu','Ituri',2], ['Nia-Nia','Ituri',1], ['Nizi','Ituri',14], ['Rwampara','Ituri',7], ['Tchomia','Ituri',1],
  ['Beni','North Kivu',4], ['Butembo','North Kivu',6], ['Kalunguta','North Kivu',2], ['Katwa','North Kivu',9], ['Kyondo','North Kivu',2], ['Lubero','North Kivu',1], ['Musienene','North Kivu',1], ['Vuhovi','North Kivu',2], ['Wamba','Haut-Uélé',2], ['Bafwasende','Tshopo',2],
);
for my $row (@sep8) { update_case($row->[0], $row->[1], '2026-09-08', $row->[2], '2026-09-09', '2026-09-08_INSP_report.pdf', 117); }

for my $row (['Mahagi','Ituri'], ['Tshopo','Tshopo'], ['Wanie-Rukula','Tshopo'], ['Buta','Bas-Uélé']) {
  my $entry = find_active($row->[0], $row->[1]);
  $entry->{status} = 'silent';
  $entry->{spread_description} .= ' WHO Weekly External Situation Report 17 (data as of 6 September 2026) lists this among health zones with no new confirmed case during the most recent 21 days; the outbreak is therefore classified as silent.';
  add_history($entry, 'AfroWHO', undef, '2026-09-06_afro_who_reports.pdf');
  $revised{entry_key($entry)} = 1;
}

my $kayna = find_active('Kayna', 'North Kivu');
$kayna->{source} //= [];
if (!grep { $_ eq 'AfroWHO' } @{$kayna->{source}}) { push @{$kayna->{source}}, 'AfroWHO'; $source_added{entry_key($kayna)} = 1; }
$kayna->{spread_description} .= ' WHO Weekly External Situation Report 17 (data as of 6 September 2026) identifies Kayna as the latest affected health zone in North Kivu; it gives no more precise case date or pathway.';
add_history($kayna, 'AfroWHO', undef, '2026-09-06_afro_who_reports.pdf');

for my $file (@files) { push @$screened, { source => $file->[0], date_of_screening => '2026-09-09', file_name => $file->[2] }; }

for my $entry (@$summary) {
  die "Malformed source array for $entry->{location}\n" unless ref $entry->{source} eq 'ARRAY' && set_size(@{$entry->{source}}) == @{$entry->{source}};
  die "Missing report history for $entry->{location}\n" unless ref $entry->{report_history} eq 'ARRAY';
  my @history_files = map { $_->{file_name} } grep { defined $_->{file_name} } @{$entry->{report_history}};
  die "Duplicate report history file for $entry->{location}\n" unless set_size(@history_files) == @history_files;
}
die "Duplicate screening record\n" unless set_size(map { $_->{file_name} } @$screened) == @$screened;

atomic_write($summary_path, $summary);
atomic_write($screened_path, $screened);
print JSON::PP->new->canonical->encode({revised_distinct_entries => scalar(keys %revised), additional_source_distinct_entries => scalar(keys %source_added), histories_appended => $histories_appended}), "\n";
