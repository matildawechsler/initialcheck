suppressMessages({ library(haven) })
path <- "C:/Users/[user].[host]/[claude-code]/R2 Initial Check/Submissions/027 Lee Lonelihood/Initial Check Outputs/ReproAI check/replication_loneliness_dataset.dta"
d <- read_dta(path)
d$ragey_b <- d$r6agey_e; d$rproxy <- d$r6proxy; d$rcesd_lonely <- d$r6flone
d$rmstat <- d$r6mstat; d$rshlt <- d$r6shlt
d$rhighbp<-d$r6hibpe; d$rdiab<-d$r6diabe; d$rcancer<-d$r6cancre; d$rlung<-d$r6lunge
d$rheart<-d$r6hearte; d$rstroke<-d$r6stroke; d$rarthr<-d$r6arthre; d$rpsyche<-d$r6psyche
d$rhomecare<-d$r6homcar; d$rdoctorvisits<-d$r6doctim
d$grossmotor<-d$r6grossa; d$finemotor<-d$r6finea
d$lonely <- NA; d$lonely[d$rcesd_lonely==1]<-1; d$lonely[d$rcesd_lonely==0]<-0
d$female <- as.numeric(d$ragender==2)
d$chronic_n <- rowSums(cbind(d$rhighbp,d$rdiab,d$rcancer,d$rlung,d$rheart,d$rstroke,d$rarthr,d$rpsyche), na.rm=TRUE)
d$marital <- NA
d$marital[d$rmstat==1]<-1; d$marital[d$rmstat==2]<-2; d$marital[d$rmstat==3]<-3
d$marital[d$rmstat==4]<-4; d$marital[d$rmstat==5]<-5; d$marital[d$rmstat==7]<-6; d$marital[d$rmstat==8]<-7
d$homecare<-as.numeric(d$rhomecare==1); d$docvisits<-d$rdoctorvisits; d$srh<-d$rshlt
sel <- d[!is.na(d$ragey_b)&d$ragey_b>=65 & !is.na(d$rproxy)&d$rproxy==0,]
vars <- c("lonely","female","marital","srh","chronic_n","grossmotor","finemotor","homecare","docvisits")
s <- sel[complete.cases(sel[,vars]),]
cat("N =", nrow(s), "\n\n")

# ---- TABLE 3: chi-square tests (reported) ----
cat("=== TABLE 3 chi-square (reported: gender 91.07; marital 1030.72; srh 421.60; homecare 62.32) ===\n")
cat("gender chi2:", round(chisq.test(table(s$female, s$lonely))$statistic,2), "\n")
cat("marital chi2:", round(chisq.test(table(s$marital, s$lonely))$statistic,2), "\n")
cat("srh chi2:", round(chisq.test(table(s$srh, s$lonely))$statistic,2), "\n")
cat("homecare chi2:", round(chisq.test(table(s$homecare, s$lonely))$statistic,2), "\n")
# effect sizes
v <- function(x,y){k<-min(nrow(table(x,y))-1,ncol(table(x,y))-1); sqrt(chisq.test(table(x,y))$statistic/(length(x)*k))}
cat("gender V(phi):", round(v(s$female,s$lonely),2), " marital V:", round(v(s$marital,s$lonely),2),
    " srh V:", round(v(s$srh,s$lonely),2), " homecare phi:", round(v(s$homecare,s$lonely),2), "\n")

# ---- TABLE 4: t-tests (reported t: age 11.50; chronic 13.09; gross 20.55; fine 14.96; docvisits 6.84) ----
cat("\n=== TABLE 4 t-tests (pooled, 'variances equal') ===\n")
for (vname in c("ragey_b","chronic_n","grossmotor","finemotor","docvisits")) {
  tt <- t.test(s[[vname]] ~ s$lonely, var.equal=TRUE)
  cat(sprintf("%-12s t=%.2f  mean0=%.2f sd0=%.2f mean1=%.2f sd1=%.2f\n", vname, tt$statistic,
      tt$estimate[1], sd(s[[vname]][s$lonely==0]), tt$estimate[2], sd(s[[vname]][s$lonely==1])))
}

# ---- Classification with 0.19 cutoff (reported: yes 77.35%, no 66.37%, overall 68.51%) ----
s$srh_cat <- factor(s$srh, levels=1:5, labels=c("Excellent","VeryGood","Good","Fair","Poor"))
s$mar_cat <- NA
s$mar_cat[s$marital==1]<-"Married"; s$mar_cat[s$marital==2]<-"SpouseAbsent"; s$mar_cat[s$marital==3]<-"Partnered"
s$mar_cat[s$marital==4]<-"SepDiv"; s$mar_cat[s$marital==5]<-"SepDiv"; s$mar_cat[s$marital==6]<-"Widowed"; s$mar_cat[s$marital==7]<-"NeverMarried"
m <- glm(lonely ~ srh_cat + chronic_n + grossmotor + finemotor + factor(mar_cat), data=s, family=binomial)
phat <- predict(m, type="response")
pred <- as.numeric(phat >= 0.19)
cat("\n=== CLASSIFICATION cutoff .19 (reported yes 77.35%, no 66.37%, overall 68.51%) ===\n")
tab <- table(pred, s$lonely)
cat("confusion (rows=pred:0/1, cols=actual:0/1):\n"); print(tab)
yes_sens <- sum(pred==1 & s$lonely==1)/sum(s$lonely==1)
no_spec <- sum(pred==0 & s$lonely==0)/sum(s$lonely==0)
overall <- mean(pred==s$lonely)
cat(sprintf("sensitivity(no)=%.4f  specificity(yes)=%.4f  overall=%.4f\n", no_spec, yes_sens, overall))
