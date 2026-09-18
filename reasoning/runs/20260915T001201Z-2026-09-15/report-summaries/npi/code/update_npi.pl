use strict;
use warnings;
use utf8;
use JSON::PP;

my $root = '/work/data/npi-summaries';
my $npi_path = "$root/npi_summary.json";
my $screened_path = "$root/screened_reports.json";
my $json = JSON::PP->new->utf8->pretty->canonical;

sub read_array {
    my ($file) = @_;
    open my $fh, '<:raw', $file or die "Cannot read $file: $!";
    local $/;
    my $raw = <$fh>;
    close $fh or die "Cannot close $file: $!";
    my $value = $json->decode($raw);
    die "$file must contain a JSON array" unless ref($value) eq 'ARRAY';
    return $value;
}

sub write_atomic {
    my ($file, $value) = @_;
    my $temp = "$file.tmp-$$";
    open my $fh, '>:raw', $temp or die "Cannot write $temp: $!";
    print {$fh} $json->encode($value), "\n" or die "Cannot write $temp: $!";
    close $fh or die "Cannot close $temp: $!";
    rename $temp, $file or die "Cannot replace $file: $!";
}

my $npi = read_array($npi_path);
my $screened = read_array($screened_path);
my %changes = (added => 0, sourceAdded => 0, revised => 0, histories => 0, screened => 0);

sub report { return { source => $_[0], date_report => $_[1], file_name => $_[2] }; }

sub update {
    my ($index, $suffix, $reports) = @_;
    my $entry = $npi->[$index] // die "Missing NPI entry $index";
    if (index($entry->{npi_description}, $suffix) < 0) {
        $entry->{npi_description} .= " $suffix";
        $changes{revised}++;
    }
    for my $item (@$reports) {
        if (!grep { $_ eq $item->{source} } @{$entry->{source}}) {
            push @{$entry->{source}}, $item->{source};
            $changes{sourceAdded}++;
        }
        if (!grep { defined($_->{file_name}) && $_->{file_name} eq $item->{file_name} } @{$entry->{report_history}}) {
            push @{$entry->{report_history}}, $item;
            $changes{histories}++;
        }
    }
}

my $a05 = report('AfricaCDC', '2026-09-06', '2026-09-05_bundibugyo_sitrep.pdf');
my $a07 = report('AfricaCDC', '2026-09-08', '2026-09-07_bundibugyo_sitrep.pdf');
my $a08 = report('AfricaCDC', '2026-09-09', '2026-09-08_bundibugyo_sitrep.pdf');
my $i11 = report('INSP', '2026-09-12', '2026-09-11_INSP_report.pdf');
my $i12 = report('INSP', '2026-09-13', '2026-09-12_INSP_report.pdf');
my $all_five = [$a05, $a07, $a08, $i11, $i12];

update(0, 'On 11 September 2026, alert verification and investigation continued in six reporting affected provinces: 1,658 of 1,923 alerts were verified; all 372 validated suspected cases were investigated and 204 were transferred to transit or treatment centres. On 12 September, six provinces reported 1,978 alerts, of which 1,801 (91.1%) were verified; all 445 validated suspected cases were investigated and 197 were transferred.', $all_five);
update(3, 'Contact tracing and daily follow-up continued on 11 September 2026, when 23,416 of 26,763 contacts due for follow-up were seen (87.5%) across five provinces; contact listing around the first confirmed case was under way in Sud Ubangi. On 12 September, 24,476 of 26,816 contacts were followed up (91.3%) across the five provinces.', $all_five);
update(4, 'Safe and dignified burial activities continued on 11-12 September 2026: Ituri completed 66 then 74 burials, while the reports recorded continuing burial activities in North Kivu, Haut-Uele, Tshopo and Bas-Uele; community resistance continued to impede some activities in Ituri and North Kivu.', $all_five);
update(13, 'Point-of-entry and point-of-control screening, handwashing and prevention sensitization continued on 11 September 2026, when 269,580 travellers passed through sites in five reporting provinces (97.7% screened, 97.5% using handwashing facilities and 99.0% sensitized); all strategic sites were reported functional. On 12 September, 260,928 travellers passed through the sites (97.9% screened, 97.4% using handwashing facilities and 98.9% sensitized).', $all_five);
update(24, 'Risk communication and community engagement continued in Ituri on 11-12 September 2026 through home visits, educational talks, mass sensitization, community debates and advocacy; 172 community alerts were reported, and community feedback and resistance incidents in Nizi and Nia-Nia were addressed.', $all_five);
update(69, 'The Ituri IPC ring approach continued on 11-12 September 2026. The daily reports recorded 26 of 71 and then 28 of 66 expected rings opened, with household and health-facility decontamination continuing; 60 IPC kits were distributed to households in Mongbwalu on 12 September.', $all_five);
update(74, 'Mass, door-to-door and school-based prevention communication continued in North Kivu on 11-12 September 2026 through more than 17,000 household visits, educational talks, mass activities and briefings; community alerts and feedback resolution were also reported.', $all_five);
update(112, 'Safe and dignified burial activities in Tshopo continued on 12 September 2026: three burial alerts were recorded, three bodies were secured, and two safe and dignified burials were completed.', [$i12]);
update(113, 'Risk communication and community engagement continued in Tshopo on 11-12 September 2026 through household visits, educational talks, mass sensitization, radio programming and community-alert and feedback handling, including activities in Kisangani health zones and schools.', $all_five);
update(119, 'IPC ring operations continued in Haut-Uele on 11-12 September 2026, with rings opened around cases and decontamination of households and health facilities concentrated in Isiro and Wamba; safe and dignified burial activities continued in Isiro and Pawa.', $all_five);
update(132, 'Community sensitization continued in Haut-Uele on 11-12 September 2026 through educational talks, home visits, mass activities and community dialogue around recent cases in Wamba, Pawa and Isiro; community actors continued to notify suspected-case and death alerts.', $all_five);
update(139, 'IPC ring operations continued in Tshopo on 11-12 September 2026 around recent cases in Bafwasende, including household and health-facility decontamination and distribution of household IPC/WASH kits.', [$a07, $a08, $i11, $i12]);
update(142, 'IPC ring operations continued in North Kivu on 11-12 September 2026, with 31 rings reported open and continuing household and health-facility decontamination; safe and dignified burial activities also continued.', $all_five);
update(143, 'The IPC ring approach continued in Ganga, Bas-Uele, on 11-12 September 2026. On 12 September, decontamination of the confirmed case household and Ganga General Referral Hospital was under way.', [$i11, $i12]);
update(145, 'Triage installation and monitoring continued in Tshopo: 16 units were reported installed on 11 September 2026 and 10 on 12 September, alongside facility IPC support in five health zones.', [$a08, $i11, $i12]);
update(147, 'Community prevention communication continued in Bas-Uele on 11-12 September 2026, including school sensitization in Buta and Monga, engagement with religious and community leaders, and briefing of community and health actors.', [$a08, $i11, $i12]);
update(156, 'IPC capacity-building continued in Bas-Uele on 12 September 2026: 33 health-care providers and 13 hygienists were briefed in 15 health facilities across three health zones.', [$a05, $a08, $i12]);

sub add_entry {
    my ($entry) = @_;
    for my $existing (@$npi) {
        return if $existing->{location} eq $entry->{location}
            && $existing->{starting_date} eq $entry->{starting_date}
            && $existing->{npi_description} eq $entry->{npi_description};
    }
    push @$npi, $entry;
    $changes{added}++;
}

add_entry({ source => ['INSP'], report_history => [$i11], location => 'Sud Ubangi', starting_date => '2026-09-11', end_date => undef, npi_description => 'Contact listing began around the first confirmed case in Sud Ubangi province (reported as under way on 11 September 2026).' });
add_entry({ source => ['INSP'], report_history => [$i11, $i12], location => 'Lubunga health zone (Tshopo)', starting_date => '2026-09-11', end_date => undef, npi_description => 'Water was supplied to Lubunga as a WASH measure: 500 litres were provided on 11 and 12 September 2026.' });

for my $screen (['AfricaCDC', '2026-09-05_bundibugyo_sitrep.pdf'], ['AfricaCDC', '2026-09-07_bundibugyo_sitrep.pdf'], ['AfricaCDC', '2026-09-08_bundibugyo_sitrep.pdf'], ['INSP', '2026-09-11_INSP_report.pdf'], ['INSP', '2026-09-12_INSP_report.pdf']) {
    if (!grep { $_->{file_name} eq $screen->[1] } @$screened) {
        push @$screened, { source => $screen->[0], date_of_screening => '2026-09-15', file_name => $screen->[1] };
        $changes{screened}++;
    }
}

die "Expected 5 newly screened reports, got $changes{screened}" unless $changes{screened} == 5;
write_atomic($npi_path, $npi);
write_atomic($screened_path, $screened);
print $json->encode(\%changes), "\n";
