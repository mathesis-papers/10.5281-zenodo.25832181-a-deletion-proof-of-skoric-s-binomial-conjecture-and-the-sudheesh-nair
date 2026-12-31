A deletion proof of Škorić’s binomial conjecture and the Sudheesh–Nair variance identity

Run tectonic note.tex with Tectonic 0.17.0 or pdflatex note.tex twice.
The bibliography is included. The text and code are licensed under CC BY 4.0.

Run python3 verify.py with Python 3.8 or later. The checks use exact
rational sums. Equation (1) and positivity are checked for n = 1 through
80, r = 1 through n+10 and p in {1/3, 1/2, 3/4}. Of 12120 comparisons,
9480 test the reflection of Sudheesh and Nair's formula and the cap
update for r < n. The other 2640 check the full-row expression.

For equation (3), the weights are C(n,j) 2^j for n = 1 through 20,
or q^j for q in {1/2, 1, 2}. For 1 <= d <= r <= 21, the checker compares
the two normalized factorial moments with the covariance expression.
It checks the sign and equality criterion when h is nondecreasing.
There are 5313 comparisons, including 1771 ties under this hypothesis.
Equation (4) and its strict ordering are checked for 1 <= z <= 80.

The general identities and sharp bounds have written proofs.
SkoricTruncatedBinomialMean.result proves the non-strict comparison at
p = 1/2 for n >= 2, 1 <= r < s and 2s <= n. The private adjacent_strict
proves strict decrease for positive prefixes through index r+1 under
the ultra-log-concavity inequalities at indices 1 through r.
https://github.com/the-omega-institute/trureturing/blob/275baca4d992d4c9346f9ae8e0889b058427171c/D5/S3/Entropy/PoissonBinomial/SkoricTruncatedBinomialMean.lean
