def main():
    thetext = '''
    Python was conceived in the late 1980’s by Netherlands programmer Guido Van Rossum
    and rolled out in 1991. Developing the language was a hobby project for Van Rossum
    to keep him occupied over Christmas, though he soon began implementing the language
    at his employer Centrum Wiskunde & Informatica (CWI). The name of the language was
    inspired by Monty Python’s Flying Circus, and today users of this code often work
    in references to Monty Python.

    Python is one of the most popular programming languages in the world. As a scripting
    language that can automate a complex series of tasks, Python is used on the back end
    of many web applications, games, and digital and animated special effects. Sites like
    YouTube and Instagram are among some of the titans that rely on this language to
    support both front-end and back-end functionality.
    '''

    print(thetext)

    # -------------------------------------------------------
    # Assignment statements start here
    # -------------------------------------------------------

    # 1. Print the LENGTH of the text
    print("Original length of the text:", len(thetext))

    # 2. Remove beginning and trailing spaces
    thetext = thetext.strip()

    # 3. Print the new LENGTH
    print("New length after strip:", len(thetext))

    # 4. Count number of times 'the' appears
    the_count = thetext.count("the")
    print("Count of the word 'the':", the_count)

    # 5. Check if the word 'little' is found
    if "little" in thetext:
        print("'little' was found.")
    else:
        print("'little' was NOT found.")

    # 6. Check if the word 'titan' is found
    if "titan" in thetext:
        print("'titan' was found.")
    else:
        print("'titan' was NOT found.")

    # 7. Find the position of 'appl'
    appl_pos = thetext.find("appl")
    print("Position of 'appl':", appl_pos)

    # 8. Copy string into thetext2
    thetext2 = thetext

    # 9. Replace 'Python' with 'PYTHON'
    thetext2 = thetext2.replace("Python", "PYTHON")

    # 10. Print thetext2
    print("\nModified text:\n")
    print(thetext2)

    return

main()
