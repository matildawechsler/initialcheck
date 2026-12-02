# Verify reported chi-square values against reported Table 3 cell counts
# Gender (n=9055)
g <- matrix(c(550, 1216, 3178, 4111), nrow=2, byrow=TRUE)  # male/female x lonely/not
dimnames(g) <- list(c("Male","Female"), c("Lonely","Not"))
cat("=== GENDER ===\n")
print(g)
cat("total:", sum(g), " chi2 (no corr):", round(chisq.test(g, correct=FALSE)$statistic,2),
    " chi2 (Yates):", round(chisq.test(g)$statistic,2), "\n\n")

# Marital (from Table 3 counts; n=9035)
m <- matrix(c(422,4691, 40,34, 21,128, 33,54, 168,472, 1002,1736, 60,174),
            nrow=7, byrow=TRUE)
dimnames(m) <- list(c("Married","SpouseAbsent","Partnered","Separated","Divorced","Widowed","NeverMarried"),
                    c("Lonely","Not"))
cat("=== MARITAL (7 categories) ===\n")
print(m)
cat("col totals: lonely=", sum(m[,1]), " not=", sum(m[,2]), " total=", sum(m), "\n")
cat("chi2:", round(chisq.test(m, correct=FALSE)$statistic,2), " df:", chisq.test(m, correct=FALSE)$parameter, "\n\n")

# Also with Separated+Divorced combined (6 categories, as in Table 5)
m6 <- rbind(m[1:3,], m[4,]+m[5,], m[6,], m[7,])
cat("=== MARITAL (6 categories: Sep+Div combined) ===\n")
print(m6)
cat("col totals: lonely=", sum(m6[,1]), " not=", sum(m6[,2]), " total=", sum(m6), "\n")
cat("chi2:", round(chisq.test(m6, correct=FALSE)$statistic,2), "\n\n")

# SRH (n=9055)
s <- matrix(c(91,821, 345,2202, 531,2524, 504,1339, 295,403), nrow=5, byrow=TRUE)
dimnames(s) <- list(c("Excellent","VeryGood","Good","Fair","Poor"), c("Lonely","Not"))
cat("=== SRH ===\n")
print(s)
cat("total:", sum(s), " chi2:", round(chisq.test(s, correct=FALSE)$statistic,2), "\n\n")

# Home care (n=9055)
h <- matrix(c(217,487, 1549,6802), nrow=2, byrow=TRUE)
dimnames(h) <- list(c("Yes","No"), c("Lonely","Not"))
cat("=== HOME CARE ===\n")
print(h)
cat("total:", sum(h), " chi2:", round(chisq.test(h, correct=FALSE)$statistic,2), "\n")
