use strict;
use warnings;
use JSON::PP;

my $json = JSON::PP->new->utf8->pretty;

sub read_json {
    my ($path) = @_;
    open my $fh, '<:raw', $path or die "Cannot read $path: $!";
    local $/;
    my $content = <$fh>;
    close $fh;
    return $json->decode($content);
}

sub write_json {
    my ($path, $data) = @_;
    open my $fh, '>:raw', $path or die "Cannot write $path: $!";
    print {$fh} $json->encode($data);
    close $fh;
}

my $summary = read_json('/work/data/context-summaries/context_summary.json');
my $screened = read_json('/work/data/context-summaries/screened_reports.json');

sub history {
    my ($date_report, $file_name, $source) = @_;
    $source //= 'INSP';
    return { source => $source, date_report => $date_report, file_name => $file_name };
}

sub update_entry {
    my ($index, $suffix, @histories) = @_;
    my $item = $summary->[$index] or die "Missing summary entry $index";
    $item->{context_description} .= $suffix;
    for my $entry (@histories) {
        my $seen = grep { defined $_->{file_name} && $_->{file_name} eq $entry->{file_name} } @{ $item->{report_history} };
        push @{ $item->{report_history} }, $entry unless $seen;
    }
}

my $insp14 = '2026-09-14_INSP_report.pdf';
my $insp15 = '2026-09-15_INSP_report.pdf';

update_entry(181,
    ' National contact follow-up improved to 89.3% on 14 September 2026, but fell to 87.4% on 15 September; it remained below target in Sud Ubangi (41.0%), Bas-Uele (78.5% then 67.9%), Tshopo (79.3% then 75.5%) and Haut-Uele (83.1% then 81.1%).',
    history('2026-09-15', $insp14), history('2026-09-16', $insp15));

update_entry(150,
    ' On 14 September 2026, contact follow-up in Haut-Uele improved to 83.1% but remained below the 85% threshold; it fell to 81.1% on 15 September. Point-of-entry/control reporting remained incomplete at 63.6% (7 of 11 reports) on both days because Dusu, Apodo, Aungba and Gossamu lacked connectivity.',
    history('2026-09-15', $insp14), history('2026-09-16', $insp15));

update_entry(156,
    ' On 14 September 2026, point-of-entry/control reporting completeness in Tshopo fell to 44.4% (8 of 18 reports); by 15 September it had recovered to 60.0% (18 of 30), but only 18 of 30 planned sites were active. On 15 September, a body at Horizon Medical Centre in Makiso-Kisangani was not swabbed because no sampling team was mobilised, leaving the death untested.',
    history('2026-09-15', $insp14), history('2026-09-16', $insp15));

update_entry(206,
    ' On 15 September 2026, only 14 of 41 Bas-Uele points of control and reinforced points of entry (34.1%) were active; sites also lacked trained health personnel and faced mobility and connectivity problems, further limiting surveillance capacity.',
    history('2026-09-16', $insp15));

update_entry(214,
    ' On 14 September 2026, Bas-Uele contact follow-up was 78.5% (146 of 186 contacts); it fell to 67.9% (169 of 249) on 15 September, remaining below the 85% threshold.',
    history('2026-09-15', $insp14), history('2026-09-16', $insp15));

update_entry(191,
    ' On 14 September 2026, North Kivu treatment occupancy reached 152.6%, with 45% of hospitalised patients managed outside designated treatment centres and no beds available in Butembo or Katwa. On 15 September, occupancy eased to 94.7% but remained near saturation; 42.1% of hospitalised patients were still outside designated structures and no beds were available in Butembo or Katwa.',
    history('2026-09-15', $insp14), history('2026-09-16', $insp15));

update_entry(209,
    ' On 14 September 2026, only 21 of 57 expected infection-prevention rings (36.8%) were opened; Nizi decontamination teams were on strike over non-payment, and Lita lacked PPE. On 15 September, ring opening remained low (26 of 42, 61.9%), shortages of decontamination teams persisted in Komanda and Mangala, and Lita still lacked PPE.',
    history('2026-09-15', $insp14), history('2026-09-16', $insp15));

update_entry(232,
    ' On 14 September 2026, a validated intercepted body at the Uguro point of control in Mahagi Health Zone was not swabbed. On 15 September, ten bodies in Fataki and Mandima Health Zones were not swabbed because of insufficient inputs and teams and because families refused, limiting death ascertainment.',
    history('2026-09-15', $insp14), history('2026-09-16', $insp15));

update_entry(166,
    ' On 14 September 2026, among 13 highly exposed frontline personnel at Bafwandambo Health Centre, only one had accepted vaccination and the others had refused, indicating limited acceptance of this response measure.',
    history('2026-09-15', $insp14));

update_entry(176,
    ' On 15 September 2026, one safe and dignified burial in Haut-Uele could not be performed because of community resistance.',
    history('2026-09-16', $insp15));

update_entry(216,
    ' On 15 September 2026, most essential-service facilities in Bafwasende remained without PPE, sustaining the infection-prevention capacity gap.',
    history('2026-09-16', $insp15));

push @$summary, {
    source => ['AfricaCDC'],
    report_history => [history('2026-09-10', '2026-09-09_bundibugyo_sitrep.pdf', 'AfricaCDC')],
    category => 'risk_assessment',
    location => 'South Ubangi Province',
    starting_date => '2026-09-07',
    end_date => undef,
    context_description => 'Africa CDC assessed the epidemiological risk as High after a traveller used public river transport and stayed in multiple high-transmission provinces; local response capacity also lacked sampling kits and faced difficulty tracing all contacts from the river journey.'
};

push @$summary, {
    source => ['INSP'],
    report_history => [history('2026-09-15', $insp14)],
    category => 'community_behavior',
    location => 'Rwampara Health Zone',
    starting_date => '2026-09-14',
    end_date => undef,
    context_description => 'At the Dele point of control, a person whose alert was validated refused transfer, limiting isolation and containment in Rwampara Health Zone.'
};

push @$summary, {
    source => ['INSP'],
    report_history => [history('2026-09-15', $insp14)],
    category => 'health_system',
    location => 'North Kivu Province',
    starting_date => '2026-09-14',
    end_date => undef,
    context_description => 'The North Kivu IPC/WASH workforce faced an incentive-roster mismatch: 86.6% of pillar members were not aligned on the INSP motivation list, constraining the availability and motivation of infection-prevention personnel.'
};

my @new_screens = (
    { source => 'AfricaCDC', date_of_screening => '2026-09-17', file_name => '2026-09-09_bundibugyo_sitrep.pdf' },
    { source => 'AfricaCDC', date_of_screening => '2026-09-17', file_name => '2026-09-13_bundibugyo_sitrep.pdf' },
    { source => 'INSP', date_of_screening => '2026-09-17', file_name => $insp14 },
    { source => 'INSP', date_of_screening => '2026-09-17', file_name => $insp15 }
);
for my $entry (@new_screens) {
    my $seen = grep { $_->{file_name} eq $entry->{file_name} } @$screened;
    push @$screened, $entry unless $seen;
}

write_json('/work/tmp/context_summary.new.json', $summary);
write_json('/work/tmp/screened_reports.new.json', $screened);
