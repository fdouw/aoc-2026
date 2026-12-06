
alias time := time-day
alias all := time-all


day DAY:
    python day{{ if DAY =~ '\d\d' { DAY } else { "0" + DAY } }}.py

time-all:
    cat day*.py | time -p python

time-day DAY:
    time -p python day{{ if DAY =~ '\d\d' { DAY } else { "0" + DAY } }}.py