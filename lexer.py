import re

def get_input():
    return "x = 10 + 5"

def remove_whitespace(text):
    return re.sub(r"\s+", "", text)

def tokenize(text):

    token_patterns = [
        ("IDENTIFIER", r"[a-zA-Z][a-zA-Z0-9]*"),   
        ("NUMBER", r"[0-9]+"),                  
        ("PLUS_OP", r"\+"),                       
    ]

    tokens = []
    position = 0

    while position < len(text):

        match_found = False

        for token_type, pattern in token_patterns:

            regex = re.compile(pattern)
            match = regex.match(text, position)

            if match:
                lexeme = match.group(0)
                tokens.append((lexeme, token_type))
                position = match.end()
                match_found = True
                break

        if not match_found:
            print(f"Lexical Error: Unexpected character '{text[position]}' at position {position}")
            position += 1

    return tokens

def main():
    input_string = get_input()
    print("Input String:", input_string)

    cleaned_string = remove_whitespace(input_string)
    print("After Removing Whitespace:", cleaned_string)

    tokens = tokenize(cleaned_string)

    print("\nGenerated Tokens:")
    for token in tokens:
        print(token)

main()