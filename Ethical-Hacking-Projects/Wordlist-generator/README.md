# Commands to use for wordlist generate

# Provide alias, nickname, pet name
python3 wordlist_generator.py -f John -l Doe -a Jonny -n Jay -e Buddy -d 1998-05-15 -p 1234567890 -s '!@#' -o wordlist.txt

python3 wordlist_generator.py -f john -l duo -d 1998-05-15 -p 1234567890 -s '!@#' -o wordlist.txt

# Interactive mode (now asks for all new fields)
python3 wordlist_generator.py --interactive
