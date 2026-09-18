use strict;
use warnings;
use JSON::PP qw(decode_json encode_json);
use File::Basename qw(dirname basename);

my $root = '/work';
my $summary_path = "$root/data/npi-summaries/npi_summary.json";
my $screened_path = "$root/data/npi-summaries/screened_reports.json";
my $file_name = '2026-09-04_INSP_report.pdf';
my $history = { source => 'INSP', date_report => '2026-09-05', file_name => $file_name };

sub read_array {
  my ($file) = @_;
  open my $fh, '<:raw', $file or die "Cannot read $file: $!";
  local $/;
  my $content = <$fh>;
  close $fh;
  my $value = decode_json($content);
  die "$file must contain a JSON array" unless ref($value) eq 'ARRAY';
  return $value;
}

sub write_atomic {
  my ($file, $value) = @_;
  my $temp = dirname($file) . '/.' . basename($file) . '.' . $$ . '.tmp';
  open my $fh, '>:raw', $temp or die "Cannot write $temp: $!";
  print {$fh} JSON::PP->new->utf8->pretty->canonical(0)->encode($value);
  close $fh or die "Cannot close $temp: $!";
  rename $temp, $file or die "Cannot replace $file: $!";
}

my $summary = read_array($summary_path);
my $screened = read_array($screened_path);
die "$file_name is already recorded as screened" if grep { $_->{file_name} eq $file_name } @$screened;

my %updates = (
  0 => 'On 4 September 2026, alert investigation continued across the six affected provinces: 2,144 alerts were recorded, 1,955 (91.2%) verified, and all 399 validated suspected alerts investigated; 222 suspected cases were referred to transit or treatment centres.',
  3 => 'On 4 September 2026, 21,909 of 25,500 contacts (86.0%) were followed up across the six affected provinces; coverage was 89.8% in Ituri, 83.3% in North Kivu, 73.9% in Tshopo, 72.1% in Haut-Uele and 69.7% in Bas-Uele.',
  13 => 'On 4 September 2026, traveller screening, handwashing and prevention sensitization continued at points of entry and control across the six affected provinces: 98.1% of 267,016 travellers were screened, 98.1% used handwashing facilities and 99.0% were sensitized. In Bas-Uele, two new control points (PK3 Ango and PK5 Dakwa) were activated and supplied with handwashing devices.',
  24 => 'On 4 September 2026, risk communication in Ituri included a meeting with the population of the 11-village Bayaku grouping, individual engagement with family members and caregivers at a treatment centre, and prevention sensitization of 35 people.',
  69 => 'On 4 September 2026, Ituri opened 12 of 41 expected IPC rings, decontaminated 69 of 71 identified households and four of five identified health facilities.',
  110 => 'On 4 September 2026, IPC follow-up in Tshopo covered 11 health facilities, with 112 providers and 51 IPC/WASH supervisors briefed and seven triage units installed.',
  113 => 'On 4 September 2026, RCCE in Tshopo sensitized 1,302 people, clarified two rumours, collected two community-feedback items, distributed prevention materials and trained 36 people in community engagement at Belika in Bafwasende health zone.',
  126 => 'On 4 September 2026, IPC/WASH supplies were delivered to 10 control points in the Buta, Koteli, Titule and Ganga health zones of Bas-Uele.',
  127 => 'On 4 September 2026, 52 health-care providers, including 13 hygienists, in Bas-Uele were briefed on hand hygiene and health-care waste management as IPC measures.',
  139 => q{On 4 September 2026, no IPC rings could be opened around Tshopo's 20th, 21st and 22nd cases because of community resistance and missing addresses; IPC follow-up continued at 11 health facilities.},
  140 => 'On 4 September 2026, RCCE in North Kivu conducted 13,465 household visits reaching 40,196 people, held 49 educational talks, five community dialogues and six mass-communication activities, and resolved five of eight captured feedback or misinformation items within 48 hours.',
  143 => 'On 4 September 2026, Bas-Uele reported that no IPC rings had been opened and no households decontaminated; Ganga and Viadana General Referral Hospitals still lacked triage circuits.',
  145 => 'On 4 September 2026, seven triage units were installed during IPC follow-up in Tshopo; 46 of 79 health facilities under surveillance had IPC kits and a triage circuit.',
  148 => 'On 4 September 2026, 46 safe and dignified burials were carried out in North Kivu; security personnel accompanied burial teams at the Bundji, Butala, Kasitu and Kimbangu cemeteries.'
);

for my $index (sort { $a <=> $b } keys %updates) {
  my $entry = $summary->[$index] or die "Missing expected NPI entry at index $index";
  die "Invalid expected NPI entry at index $index" unless ref($entry->{report_history}) eq 'ARRAY' && defined $entry->{npi_description};
  push @{$entry->{source}}, 'INSP' unless grep { $_ eq 'INSP' } @{$entry->{source}};
  push @{$entry->{report_history}}, { %$history } unless grep { ($_->{file_name} // '') eq $file_name } @{$entry->{report_history}};
  $entry->{npi_description} .= ' ' . $updates{$index};
}

push @$screened, { source => 'INSP', date_of_screening => '2026-09-06', file_name => $file_name };
write_atomic($summary_path, $summary);
write_atomic($screened_path, $screened);
