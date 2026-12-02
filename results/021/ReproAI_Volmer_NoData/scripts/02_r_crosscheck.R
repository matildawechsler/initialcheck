# Independent second-language cross-check (R) of the key reported test statistics.
# Inputs transcribed from manuscript Appendix A. Prints reported vs recomputed p and partial eta2.
cat("==== START R cross-check ====\n"); cat(R.version.string, "\n")
tests <- data.frame(
  label = c("A.12 cond","A.12 sex","A.12 inter","A.17 cond","A.17 sex","A.17 inter","A.32 cond","A.32 sex","A.32 inter",
            "A.34 cond","A.34 sex","A.34 inter","A.36 cond","A.36 sex","A.36 inter"),
  F = c(1.023,.071,.011,.002,.916,.412,.564,.008,1.074,8.312,29.748,1.584,6.188,41.541,2.467),
  df2 = c(476,476,476,472,472,472,501,501,501,501,501,501,501,501,501),
  p_rep = c(.312,.790,.916,.961,.339,.521,.453,.928,.300,.004,NA,.209,.013,NA,.117),   # NA = '<.001'
  pes_rep = c(.002,0,0,0,.002,.001,.001,0,.002,.016,.056,.003,.012,.077,.005))
tests$p_calc <- pf(tests$F, 1, tests$df2, lower.tail = FALSE)
tests$pes_calc <- tests$F / (tests$F + tests$df2)
print(transform(tests, p_calc = round(p_calc, 4), pes_calc = round(pes_calc, 4)), row.names = FALSE)
# one-sample t: p and d
for (z in list(c(480,.2164,.71136), c(476,-.178,.766), c(505,-.4941,1.09652))) {
  n <- z[1]; m <- z[2]; s <- z[3]; t <- m/(s/sqrt(n))
  cat(sprintf("n=%d t=%.3f p2=%.2e d=%.3f\n", n, t, 2*pt(-abs(t), n-1), m/s))
}
cat("text F(1,501)=8.31 p=", round(pf(8.31,1,501,lower.tail=FALSE),4), "; 6.19 p=", round(pf(6.19,1,501,lower.tail=FALSE),4), "\n")
cat("==== END R cross-check (status: OK) ====\n")
