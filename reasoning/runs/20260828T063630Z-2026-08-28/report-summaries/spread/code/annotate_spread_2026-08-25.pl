use strict;
use warnings;
use utf8;
use JSON::PP;
use File::Basename qw(dirname basename);

my $file = '/work/data/spread-summaries/spread_summary.json';
my $report_file = '2026-08-25_INSP_report.pdf';
my $json = JSON::PP->new->utf8->canonical(0)->pretty(1);
open my $in, '<:raw', $file or die "Cannot read $file: $!\n";
local $/;
my $summary = $json->decode(<$in>);
close $in or die "Cannot close $file: $!\n";
die "$file must contain a JSON array\n" unless ref($summary) eq 'ARRAY';

my %notes = (
  "DRC|country|" => 'INSP recorded 57 new confirmed cases on 25 August 2026—34 in Ituri, 18 in North Kivu and 5 in Haut-Uélé—and reported that no new health zone had been affected in the preceding 24 hours.',
  "Ituri|province|Ituri" => 'On 25 August 2026, INSP recorded 34 new confirmed cases in Ituri and no newly affected health zone.',
  "North Kivu|province|North Kivu" => 'On 25 August 2026, INSP recorded 18 new confirmed cases in North Kivu and no newly affected health zone.',
  "Haut-Uélé|province|Haut-Uélé" => 'On 25 August 2026, INSP recorded 5 new confirmed cases in Haut-Uélé and no newly affected health zone.',
  "Bambu|health_zone|Ituri" => 'INSP recorded 9 new confirmed cases in this Ituri health zone on 25 August 2026.',
  "Bunia|health_zone|Ituri" => 'INSP recorded 5 new confirmed cases in this Ituri health zone on 25 August 2026.',
  "Lolwa|health_zone|Ituri" => 'INSP recorded 1 new confirmed case in this Ituri health zone on 25 August 2026.',
  "Mambasa|health_zone|Ituri" => 'INSP recorded 3 new confirmed cases in this Ituri health zone on 25 August 2026.',
  "Mongbwalu|health_zone|Ituri" => 'INSP recorded 2 new confirmed cases in this Ituri health zone on 25 August 2026.',
  "Nia-Nia|health_zone|Ituri" => 'INSP recorded 6 new confirmed cases in this Ituri health zone on 25 August 2026.',
  "Nizi|health_zone|Ituri" => 'INSP recorded 6 new confirmed cases in this Ituri health zone on 25 August 2026.',
  "Nyankunde|health_zone|Ituri" => 'INSP recorded 1 new confirmed case in this Ituri health zone on 25 August 2026.',
  "Rwampara|health_zone|Ituri" => 'INSP recorded 1 new confirmed case in this Ituri health zone on 25 August 2026.',
  "Butembo|health_zone|North Kivu" => 'INSP recorded 6 new confirmed cases in this North Kivu health zone on 25 August 2026.',
  "Kalunguta|health_zone|North Kivu" => 'INSP recorded 1 new confirmed case in this North Kivu health zone on 25 August 2026.',
  "Katwa|health_zone|North Kivu" => 'INSP recorded 9 new confirmed cases in this North Kivu health zone on 25 August 2026.',
  "Musienene|health_zone|North Kivu" => 'INSP recorded 2 new confirmed cases in this North Kivu health zone on 25 August 2026.',
  "Isiro|health_zone|Haut-Uélé" => 'INSP recorded 4 new confirmed cases in this Haut-Uélé health zone on 25 August 2026.',
  "Wamba|health_zone|Haut-Uélé" => 'INSP recorded 1 new confirmed case in this Haut-Uélé health zone on 25 August 2026.'
);

my $updated = 0;
for my $entry (@$summary) {
  my $key = join('|', $entry->{location} // '', $entry->{location_level} // '', $entry->{province} // '');
  next unless exists $notes{$key};
  next unless ref($entry->{report_history}) eq 'ARRAY' && grep { defined $_->{file_name} && $_->{file_name} eq $report_file } @{$entry->{report_history}};
  next if (($entry->{spread_description} // '') =~ /\Q$notes{$key}\E/);
  $entry->{spread_description} = ($entry->{spread_description} // '') . ' ' . $notes{$key};
  $updated++;
}
die "Expected 19 descriptions to be annotated; got $updated\n" unless $updated == 19;
my $tmp = dirname($file) . '/.' . basename($file) . '.' . $$ . '.tmp';
open my $out, '>:raw', $tmp or die "Cannot write $tmp: $!\n";
print {$out} $json->encode($summary) or die "Cannot write $tmp: $!\n";
close $out or die "Cannot close $tmp: $!\n";
rename $tmp, $file or die "Cannot rename $tmp to $file: $!\n";
print "annotated=$updated\n";
