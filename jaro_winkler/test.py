# pip install Levenshtein
import Levenshtein
import func

def main():
    t = "スター・プラネッツ"
    t1 = "スター・プラネッツ"
    t2 = "株式会社スター・プラネッツ"
    t3 = "株式会社スター"

    print("--- a")
    assertion(func.similarity(t, t1), Levenshtein.jaro_winkler(t, t1))
    assertion(func.similarity(t, t2), Levenshtein.jaro_winkler(t, t2))
    assertion(func.similarity(t, t3), Levenshtein.jaro_winkler(t, t3))

def assertion(a, b):
    if a == b:
        print("True ", a)
    else:
        print("False", a, b)

if __name__ == "__main__":
    main()
