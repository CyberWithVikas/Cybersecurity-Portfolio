#!/usr/bin/env python3
"""
Wordlist Generator

Generate custom password candidates from personal information.

Usage examples:
  python wordlist_generator.py -f John -l Doe -d 1990-01-01 -p 1234567890 -o wordlist.txt
  python wordlist_generator.py -f Alice -l Smith -d 19850515 --special "!@#" --max 1000
  python wordlist_generator.py --interactive
"""

import argparse
import itertools
import re
import sys
from datetime import datetime

# -------------------------------------------------------------------
# Transformation helpers
# -------------------------------------------------------------------

def leetify(s):
    """Replace letters with common leetspeak equivalents."""
    leet_map = {
        'a': '4', 'A': '4',
        'e': '3', 'E': '3',
        'i': '1', 'I': '1',
        'o': '0', 'O': '0',
        's': '5', 'S': '5',
        't': '7', 'T': '7',
        'b': '8', 'B': '8',
        'g': '9', 'G': '9',
    }
    return ''.join(leet_map.get(c, c) for c in s)

def case_variations(s):
    """Yield common case variants."""
    yield s
    yield s.lower()
    yield s.upper()
    yield s.title()
    yield s.swapcase()

def separators():
    return ['', '.', '_', '-']

def reverse_string(s):
    return s[::-1]

# -------------------------------------------------------------------
# Date parser
# -------------------------------------------------------------------

def parse_dob(dob_str):
    """
    Parse date string in common formats:
      YYYY-MM-DD, MM-DD-YYYY, DD-MM-YYYY, YYYYMMDD, etc.
    Returns (year, month, day) as integers or None.
    """
    # Try various formats
    formats = [
        '%Y-%m-%d', '%Y%m%d', '%m-%d-%Y', '%m/%d/%Y',
        '%d-%m-%Y', '%d/%m/%Y', '%m%d%Y', '%d%m%Y'
    ]
    for fmt in formats:
        try:
            dt = datetime.strptime(dob_str, fmt)
            return dt.year, dt.month, dt.day
        except ValueError:
            continue
    # If just digits, guess YYYYMMDD
    digits = re.sub(r'\D', '', dob_str)
    if len(digits) == 8:
        year = int(digits[:4])
        month = int(digits[4:6])
        day = int(digits[6:8])
        if 1900 <= year <= 2100 and 1 <= month <= 12 and 1 <= day <= 31:
            return year, month, day
    print(f"[!] Could not parse date: {dob_str}. Using None.")
    return None, None, None

def date_formats(year, month, day):
    """Yield various string representations of date."""
    if not year:
        return
    y2 = year % 100
    yield f"{day:02d}{month:02d}{y2:02d}"          # DDMMYY
    yield f"{day:02d}{month:02d}{year}"            # DDMMYYYY
    yield f"{month:02d}{day:02d}{y2:02d}"          # MMDDYY
    yield f"{month:02d}{day:02d}{year}"            # MMDDYYYY
    yield f"{y2:02d}{month:02d}{day:02d}"          # YYMMDD
    yield f"{year}{month:02d}{day:02d}"            # YYYYMMDD
    # With separators
    yield f"{day:02d}-{month:02d}-{y2:02d}"
    yield f"{day:02d}.{month:02d}.{year}"
    yield f"{month:02d}/{day:02d}/{y2:02d}"
    # Just month/day/year individually
    yield str(year)
    yield str(y2)
    yield str(month)
    yield str(day)

# -------------------------------------------------------------------
# Main generator
# -------------------------------------------------------------------

class WordlistGenerator:
    def __init__(self, first='', last='', dob=None, phone='', email='', special='',
                 min_len=0, max_len=32, max_entries=0, no_leet=False, no_reverse=False,
                 no_separators=False, no_date=False, no_phone=False, no_special=False):
        # Safely convert None to empty string
        self.first = (first or '').strip()
        self.last = (last or '').strip()
        self.phone = re.sub(r'\D', '', phone or '')  # digits only
        self.email = (email or '').strip()
        self.special = (special or '').strip()
        self.dob = dob  # tuple (year, month, day) or None

        self.min_len = min_len
        self.max_len = max_len
        self.max_entries = max_entries
        self.use_leet = not no_leet
        self.use_reverse = not no_reverse
        self.use_separators = not no_separators
        self.use_date = not no_date
        self.use_phone = not no_phone
        self.use_special = not no_special

        self.generated = set()  # to avoid duplicates

    def _add(self, s):
        """Add string if it meets length requirements."""
        if not s:
            return
        if self.min_len and len(s) < self.min_len:
            return
        if self.max_len and len(s) > self.max_len:
            return
        self.generated.add(s)

    def _generate_basic_strings(self, base_parts):
        """Given a list of parts, generate all concatenations with separators."""
        for sep in separators() if self.use_separators else ['']:
            for perm in itertools.permutations(base_parts):
                s = sep.join(perm)
                self._add(s)

    def _generate_name_variants(self):
        """Create combinations of first and last names."""
        parts = []
        if self.first:
            parts.append(self.first)
        if self.last:
            parts.append(self.last)
        if not parts:
            return

        # Case variations for each part
        case_variants = []
        for p in parts:
            variants = list(case_variations(p))
            if self.use_reverse:
                variants += [reverse_string(v) for v in variants if v]
            case_variants.append(variants)

        # Generate all combinations of case variants
        for combo in itertools.product(*case_variants):
            self._add(''.join(combo))
            if self.use_separators:
                for sep in separators():
                    if sep != '':
                        self._add(sep.join(combo))

        # Also generate full name with separators from original case
        if self.first and self.last:
            names = [self.first, self.last]
            for sep in separators():
                self._add(sep.join(names))
                if self.use_reverse:
                    self._add(sep.join([self.last, self.first]))

        # Leetspeak on simple combinations
        if self.use_leet:
            current = list(self.generated)
            for s in current:
                leet = leetify(s)
                if leet != s:
                    self._add(leet)

    def _generate_date_variants(self):
        """Add date-derived strings."""
        if not self.dob or not self.use_date:
            return
        year, month, day = self.dob
        for date_str in date_formats(year, month, day):
            self._add(date_str)

    def _generate_phone_variants(self):
        """Add phone-derived strings."""
        if not self.phone or not self.use_phone:
            return
        self._add(self.phone)
        if len(self.phone) >= 4:
            self._add(self.phone[-4:])
        if len(self.phone) >= 3:
            self._add(self.phone[:3])
        if self.use_reverse:
            self._add(reverse_string(self.phone))

    def _generate_special_variants(self):
        """Prepend/append special characters to existing strings."""
        if not self.special or not self.use_special:
            return
        self._add(self.special)

    def _combine_with_date_phone(self):
        """Combine name variants with date/phone strings."""
        base_words = []
        if self.first:
            base_words.append(self.first)
        if self.last:
            base_words.append(self.last)
        if self.dob and self.use_date:
            year, month, day = self.dob
            base_words.extend([str(year), f"{day:02d}{month:02d}", f"{month:02d}{day:02d}"])
        if self.phone and self.use_phone:
            base_words.append(self.phone)
            if len(self.phone) >= 4:
                base_words.append(self.phone[-4:])

        if len(base_words) >= 2:
            for sep in separators():
                for combo in itertools.permutations(base_words, 2):
                    s = sep.join(combo)
                    self._add(s)
                    if self.use_leet:
                        self._add(leetify(s))

    def generate(self):
        """Run all generation steps and return a list of unique entries."""
        self._generate_name_variants()
        self._generate_date_variants()
        self._generate_phone_variants()
        self._generate_special_variants()
        self._combine_with_date_phone()

        # Global leetspeak and reverse on all generated strings
        if self.use_leet:
            current = list(self.generated)
            for s in current:
                leet = leetify(s)
                if leet != s:
                    self._add(leet)

        if self.use_reverse:
            current = list(self.generated)
            for s in current:
                rev = reverse_string(s)
                if rev != s:
                    self._add(rev)

        # Prepend/append special characters (limit to avoid explosion)
        if self.special and self.use_special:
            current = list(self.generated)[:1000]  # limit to first 1000
            for ch in self.special:
                for s in current:
                    self._add(ch + s)
                    self._add(s + ch)
                    self._add(ch + s + ch)

        result = list(self.generated)
        if self.max_entries and len(result) > self.max_entries:
            result = result[:self.max_entries]
        return result

# -------------------------------------------------------------------
# CLI and interactive mode
# -------------------------------------------------------------------

def interactive_input():
    print("=== Wordlist Generator (Interactive) ===")
    first = input("First name (optional): ").strip()
    last = input("Last name (optional): ").strip()
    dob = input("Date of birth (e.g., 1990-01-01, optional): ").strip()
    phone = input("Phone number (digits only, optional): ").strip()
    email = input("Email (optional): ").strip()
    special = input("Special characters to prepend/append (e.g., !@#, optional): ").strip()

    return {
        'first': first,
        'last': last,
        'dob': dob if dob else None,
        'phone': phone,
        'email': email,
        'special': special
    }

def main():
    parser = argparse.ArgumentParser(description="Generate wordlist from personal information.")
    parser.add_argument("-f", "--first", help="First name", default='')
    parser.add_argument("-l", "--last", help="Last name", default='')
    parser.add_argument("-d", "--dob", help="Date of birth (any common format)", default=None)
    parser.add_argument("-p", "--phone", help="Phone number (digits only)", default='')
    parser.add_argument("-e", "--email", help="Email address (will be parsed for username)", default='')
    parser.add_argument("-s", "--special", help="Special characters to use (e.g., '!@#')", default='')
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    parser.add_argument("-o", "--output", default="wordlist.txt", help="Output file (default: wordlist.txt)")
    parser.add_argument("--min-len", type=int, default=0, help="Minimum password length (default: 0)")
    parser.add_argument("--max-len", type=int, default=32, help="Maximum password length (default: 32)")
    parser.add_argument("--max-entries", type=int, default=0, help="Maximum number of entries (0 = unlimited)")
    parser.add_argument("--no-leet", action="store_true", help="Disable leetspeak transformations")
    parser.add_argument("--no-reverse", action="store_true", help="Disable reverse strings")
    parser.add_argument("--no-separators", action="store_true", help="Disable separators (., _, -)")
    parser.add_argument("--no-date", action="store_true", help="Disable date-derived strings")
    parser.add_argument("--no-phone", action="store_true", help="Disable phone-derived strings")
    parser.add_argument("--no-special", action="store_true", help="Disable special characters")
    args = parser.parse_args()

    if args.interactive:
        data = interactive_input()
        args.first = data['first']
        args.last = data['last']
        args.dob = data['dob']
        args.phone = data['phone']
        args.email = data['email']
        args.special = data['special']

    # Parse DOB (if provided)
    dob_tuple = None
    if args.dob:
        year, month, day = parse_dob(args.dob)
        if year:
            dob_tuple = (year, month, day)

    # Extract email username
    email_username = ''
    if args.email and '@' in args.email:
        email_username = args.email.split('@')[0]

    # Create generator
    gen = WordlistGenerator(
        first=args.first,
        last=args.last,
        dob=dob_tuple,
        phone=args.phone,
        email=args.email,
        special=args.special,
        min_len=args.min_len,
        max_len=args.max_len,
        max_entries=args.max_entries,
        no_leet=args.no_leet,
        no_reverse=args.no_reverse,
        no_separators=args.no_separators,
        no_date=args.no_date,
        no_phone=args.no_phone,
        no_special=args.no_special
    )

    # Generate initial wordlist
    wordlist = gen.generate()

    # Add email username and its variants if provided
    if email_username:
        for var in case_variations(email_username):
            gen._add(var)
            if gen.use_leet:
                gen._add(leetify(var))
            if gen.use_reverse:
                gen._add(reverse_string(var))

    # Final list (already deduplicated inside generator)
    final_list = list(gen.generated)
    if args.max_entries and len(final_list) > args.max_entries:
        final_list = final_list[:args.max_entries]

    # Write to file
    with open(args.output, 'w') as f:
        for word in final_list:
            f.write(word + '\n')

    print(f"[*] Generated {len(final_list)} unique entries.")
    print(f"[*] Saved to {args.output}")

if __name__ == "__main__":
    main()
