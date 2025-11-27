import sys

if len(sys.argv) != 2:
    print("Usage: python palindrome_check.py <string>")
    sys.exit()

text = sys.argv[1]
rev = text[::-1]

if text == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
    #print
