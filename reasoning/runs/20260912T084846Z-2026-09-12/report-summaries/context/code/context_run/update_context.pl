use strict;
use warnings;
use JSON::PP qw(decode_json encode_json);

my $base = '/work/data/context-summaries';
my $file_name = '2026-09-10_INSP_report.pdf';
my $history = { source => 'INSP', date_report => '2026-09-11', file_name => $file_name };

sub read_json {
  my ($path) = @_;
  open my $fh, '<:encoding(UTF-8)', $path or die "Cannot read $path: $!";
  local $/;
  my $value = JSON::PP->new->decode(<$fh>);
  close $fh;
  return $value;
}

sub write_json {
  my ($path, $value) = @_;
  my $temporary = "$path.$$.tmp";
  open my $fh, '>:encoding(UTF-8)', $temporary or die "Cannot write $temporary: $!";
  print {$fh} JSON::PP->new->canonical(0)->pretty->encode($value);
  close $fh;
  rename $temporary, $path or die "Cannot replace $path: $!";
}

my $summary = read_json("$base/context_summary.json");
my $screened = read_json("$base/screened_reports.json");
my @appended_history;

sub update {
  my ($index, $addition) = @_;
  my $record = $summary->[$index];
  $record->{context_description} .= " $addition" if index($record->{context_description}, $addition) == -1;
  push @{$record->{source}}, 'INSP' unless grep { $_ eq 'INSP' } @{$record->{source}};
  unless (grep { defined $_->{file_name} && $_->{file_name} eq $file_name } @{$record->{report_history}}) {
    push @{$record->{report_history}}, { %$history };
    push @appended_history, $index;
  }
}

update(96, 'On 10 September 2026, resistance to safe and dignified burial persisted in Nyankunde, Nia-Nia, Mambasa and Rwampara Health Zones.');
update(150, 'On 10 September 2026, point-of-entry/control reporting completeness in Haut-Uele was 63.6% (7 of 11 reports); Dusu, Apodo, Aungba and Gossamu lacked internet connectivity.');
update(156, 'On 10 September 2026, contact follow-up in Tshopo was suboptimal at 72.9% (207 of 284), a marked decline noted by INSP.');
update(163, 'On 10 September 2026, the Pawa treatment centre lacked sanitation facilities, while the Isiro treatment centre lacked space, water and continuous electricity.');
update(167, 'On 10 September 2026, rumours of an “Ebola business” and demands for vaccine among frontline personnel generated two infodemics in Tshopo; both were resolved within 48 hours.');
update(177, 'On 10 September 2026, a confirmed case who had escaped the Tshopo treatment centre remained at home.');
update(183, 'On 10 September 2026, all Haut-Uele health zones had a total stockout of visibility tools and communication materials, and providers had not been paid for more than two months.');
update(191, 'On 10 September 2026, overall treatment-bed occupancy in North Kivu reached 141.4%, indicating worsening overcapacity.');
update(201, 'On 10 September 2026, only 10 of 27 identified households in North Kivu had been decontaminated (37.0%); teams still needed activation, training and motivation in Biena, Masereka, Kyondo, Mabalako and Vuhovi Health Zones, and provincial IPC deployment lacked mobility.');
update(207, 'Insecurity continued to prevent commissioning of the Avakubi point of control on 10 September 2026.');
update(209, 'On 10 September 2026, decontamination teams were insufficient in Mambasa, Mangala and Komanda; mobility was inadequate in Mambasa, Bambu, Mandima and Mangala; and IPC inputs were insufficient in Mandima. Only 25 of 83 expected IPC rings were opened (30.1%).');
update(210, 'On 10 September 2026, unpaid providers at the Nzebi, Galay, DGRPI Nizi, Base Yedi and Mabakese points of control remained on strike, disrupting operations.');
update(214, 'On 10 September 2026, contact follow-up in Bas-Uele was still suboptimal at 77.6% (104 of 134 contacts).');
update(216, 'On 10 September 2026, IPC inputs remained insufficient in Tshopo households, schools, markets and churches; only 8 of 15 expected triage circuits were installed (53.3%), and the Makiso-Kisangani General Referral Hospital incinerator remained non-functional.');

push @$summary, {
  source => ['INSP'],
  report_history => [{ %$history }],
  category => 'health_system',
  location => 'Buta Health Zone',
  starting_date => undef,
  end_date => undef,
  context_description => 'The Rubi Lisanga reference health centre in Buta Health Zone was closed for 23 days, interrupting priority activities.'
};

push @$screened, { source => 'INSP', date_of_screening => '2026-09-12', file_name => $file_name }
  unless grep { $_->{file_name} eq $file_name } @$screened;

my $output_dir = (@ARGV && $ARGV[0] eq '--commit') ? $base : '/work/tmp/context_run';
write_json("$output_dir/context_summary.json", $summary);
write_json("$output_dir/screened_reports.json", $screened);
print encode_json({ appended_history => \@appended_history, summary_length => scalar(@$summary), screened_length => scalar(@$screened) }), "\n";
