# pip install Levenshtein
import Levenshtein
import func

def main():
    t = "スター・プラネッツ"
    t1 = "スター・プラネッツ"
    t2 = "株式会社スター・プラネッツ"
    t3 = "株式会社スター"

    print("--- distance")
    assertion(func.distance(t, t1), Levenshtein.distance(t, t1))
    assertion(func.distance(t, t2), Levenshtein.distance(t, t2))
    assertion(func.distance(t, t3), Levenshtein.distance(t, t3))

    print("--- ratio")
    assertion(func.ratio(t, t1), Levenshtein.ratio(t, t1))
    assertion(func.ratio(t, t2), Levenshtein.ratio(t, t2))
    assertion(func.ratio(t, t3), Levenshtein.ratio(t, t3))

def assertion(a, b):
    if a == b:
        print("True ", a)
    else:
        print("False", a, b)

if __name__ == "__main__":
    main()
