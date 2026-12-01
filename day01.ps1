
$part1 = $part2 = 0
gc | inputs/01.txt|group|sort-object Count|select -expandProperty Name -last 3|%{$part1*=$_}
gc | inputs/01.txt|group|sort-object Count|select -expandProperty Name -first 3|%{$part2*=$_}

echo "Part1:    $part1"
echo "Part2:    $part2"