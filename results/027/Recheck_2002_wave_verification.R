# Independent re-check (Claude Opus 5.5, 2026-12-04) of submission 027 against the PUBLIC Zenodo dataset only.
# Usage: Rscript Recheck_2002_wave_verification.R "<path>/replication_loneliness_dataset.dta"
# The shipped file holds only HRS Wave 6 (2002) variables (r6*). The RAND HRS Longitudinal File (2020 wave) was NOT used: it is not publicly available and is not used with AI.
suppressMessages(library(haven))
d <- read_dta(commandArgs(TRUE)[1])
num <- function(x) as.numeric(zap_labels(x))
cat("r6iwstat table:\n"); print(table(num(d$r6iwstat), useNA="ifany"))
D <- data.frame(age=num(d$r6agey_e), proxy=num(d$r6proxy), lon=num(d$r6flone), mst=num(d$r6mstat),
  srh=num(d$r6shlt), fem=as.numeric(num(d$ragender)==2),
  chron=num(d$r6hibpe)+num(d$r6diabe)+num(d$r6cancre)+num(d$r6lunge)+num(d$r6hearte)+num(d$r6stroke)+num(d$r6psyche)+num(d$r6arthre),
  gross=num(d$r6grossa), fine=num(d$r6finea), hc=num(d$r6homcar), doc=num(d$r6doctim))
cat("mstat codes:\n"); print(table(D$mst, useNA="ifany"))
D$mar <- c(`1`=1,`2`=2,`3`=3,`4`=4,`5`=5,`6`=NA,`7`=6,`8`=7)[as.character(D$mst)]
sel <- subset(D, !is.na(age) & age>=65 & !is.na(proxy) & proxy==0)
cat("age>=65 & non-proxy:", nrow(sel), "\n")
vars <- c("lon","fem","mar","srh","chron","gross","fine","hc","doc")
s <- sel[complete.cases(sel[,vars]),]
cat("ANALYTIC N =", nrow(s), " lonely =", sum(s$lon==1), sprintf("(%.2f%%)", 100*mean(s$lon)), " not =", sum(s$lon==0), "\n")
cat("age mean/sd/min/max/mode:", round(mean(s$age),2), round(sd(s$age),2), min(s$age), max(s$age), names(which.max(table(s$age))), "\n")
cat("female n:", sum(s$fem), "\n")
cat("marital x lonely:\n"); print(table(s$mar, s$lon))
cat("mstat==6 (separated/divorced combined?) in sel:", sum(sel$mst==6, na.rm=TRUE), "\n")
chi <- function(x, correct=FALSE){ t <- table(x, s$lon); ct <- suppressWarnings(chisq.test(t, correct=correct)); k <- min(dim(t))-1
  sprintf("chi2=%.2f df=%d p=%.3g V=%.3f", ct$statistic, ct$parameter, ct$p.value, sqrt(ct$statistic/(sum(t)*k))) }
cat("gender  ", chi(s$fem), " | Yates:", chi(s$fem, TRUE), "\n")
cat("marital ", chi(s$mar), "\n")
cat("srh     ", chi(s$srh), "\n")
cat("homecare", chi(s$hc), " | Yates:", chi(s$hc, TRUE), "\n")
# Reported Table 3 marital cells
rep <- matrix(c(422,40,21,33,168,1002,60, 4691,34,128,54,472,1736,174), ncol=2)
cat("reported marital cells: lonely sum", sum(rep[,1]), " not sum", sum(rep[,2]), " chi2 =", round(chisq.test(rep, correct=FALSE)$statistic,2), "\n")
rhc <- matrix(c(217,1549,487,6802),ncol=2); cat("reported homecare cells chi2 =", round(chisq.test(rhc, correct=FALSE)$statistic,2), " Yates", round(chisq.test(rhc)$statistic,2), "\n")
cat("homecare table data:\n"); print(table(s$hc, s$lon))
hg <- function(x){ a<-x[s$lon==1]; b<-x[s$lon==0]; n1<-length(a); n0<-length(b)
  sp <- sqrt(((n1-1)*var(a)+(n0-1)*var(b))/(n1+n0-2)); dd <- (mean(a)-mean(b))/sp; J <- 1-3/(4*(n1+n0)-9)
  tt <- t.test(a,b,var.equal=TRUE)
  sprintf("m1=%.2f sd1=%.2f m0=%.2f sd0=%.2f t=%.2f p=%.3g g=%.2f", mean(a), sd(a), mean(b), sd(b), tt$statistic, tt$p.value, dd*J) }
for (v in c("age","chron","gross","fine","doc")) cat(sprintf("%-6s", v), hg(s[[v]]), "\n")
# Final model
s$srhf <- factor(s$srh); s$marf <- factor(ifelse(s$mar %in% c(4,5), 45, s$mar), levels=c(1,2,3,45,6,7))
m <- glm(lon ~ srhf + chron + gross + fine + marf, data=s, family=binomial)
co <- summary(m)$coefficients
print(round(cbind(B=co[,1], SE=co[,2], OR=exp(co[,1]), lo=exp(co[,1]-1.959964*co[,2]), hi=exp(co[,1]+1.959964*co[,2]), p=co[,4]),3))
n <- nrow(s); L0 <- m$null.deviance; L1 <- m$deviance
cat(sprintf("-2LL0=%.2f -2LL1=%.2f LR=%.2f df=%d McF=%.3f Nag=%.3f\n", L0, L1, L0-L1, m$df.null-m$df.residual, 1-L1/L0,
  (1-exp((L1-L0)/n))/(1-exp(-L0/n))))
ph <- fitted(m); pr <- ph>=.19
cat(sprintf("classif: lonely correct %.2f%%, not-lonely correct %.2f%%, overall %.2f%%\n", 100*mean(pr[s$lon==1]), 100*mean(!pr[s$lon==0]), 100*mean(pr==(s$lon==1))))
# Hosmer-Lemeshow (deciles)
g <- cut(ph, quantile(ph, 0:10/10), include.lowest=TRUE)
o <- tapply(s$lon, g, sum); e <- tapply(ph, g, sum); nn <- tapply(ph, g, length)
hl <- sum((o-e)^2/(e*(1-e/nn))); cat(sprintf("HL chi2(8)=%.2f p=%.3f (R decile grouping; Stata ties may differ)\n", hl, 1-pchisq(hl,8)))
# Forward stepwise entry p<.05 check: add each excluded var to final model
for (v in c("age","fem","hc","doc")) { m2 <- update(m, as.formula(paste(". ~ . +", v))); cat(v, "added: p =", round(anova(m, m2, test="LRT")[2,5],3), "\n") }

# Figure 1 flow chart counts
a <- as.numeric(d$r6agey_e); p <- as.numeric(d$r6proxy)
cat("Fig1: resp w6:", sum(!is.na(a)), " age<=64:", sum(!is.na(a)&a<65), " 65+:", sum(!is.na(a)&a>=65), " 65+ proxy:", sum(!is.na(a)&a>=65&p==1, na.rm=TRUE), " 65+ nonproxy:", sum(!is.na(a)&a>=65&p==0,na.rm=TRUE), "\n")
