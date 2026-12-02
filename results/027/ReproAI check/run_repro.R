suppressMessages({ library(haven) })
path <- "C:/Users/[user].[host]/[claude-code]/R2 Initial Check/Submissions/027 Lee Lonelihood/Initial Check Outputs/ReproAI check/replication_loneliness_dataset.dta"
d <- read_dta(path)
d$ragey_b <- d$r6agey_e
d$rproxy  <- d$r6proxy
d$rcesd_lonely <- d$r6flone
d$rmstat  <- d$r6mstat
d$rshlt   <- d$r6shlt
d$rhighbp <- d$r6hibpe; d$rdiab<-d$r6diabe; d$rcancer<-d$r6cancre; d$rlung<-d$r6lunge
d$rheart<-d$r6hearte; d$rstroke<-d$r6stroke; d$rarthr<-d$r6arthre; d$rpsyche<-d$r6psyche
d$rhomecare<-d$r6homcar; d$rdoctorvisits<-d$r6doctim
d$grossmotor<-d$r6grossa; d$finemotor<-d$r6finea
d$lonely <- NA; d$lonely[d$rcesd_lonely==1]<-1; d$lonely[d$rcesd_lonely==0]<-0
d$female <- as.numeric(d$ragender==2)
d$chronic_n <- rowSums(cbind(d$rhighbp,d$rdiab,d$rcancer,d$rlung,d$rheart,d$rstroke,d$rarthr,d$rpsyche), na.rm=TRUE)
# marital: map per code (rmstat==2 -> 2)
d$marital <- NA
d$marital[d$rmstat==1]<-1; d$marital[d$rmstat==2]<-2; d$marital[d$rmstat==3]<-3
d$marital[d$rmstat==4]<-4; d$marital[d$rmstat==5]<-5; d$marital[d$rmstat==7]<-6; d$marital[d$rmstat==8]<-7
d$homecare<-as.numeric(d$rhomecare==1); d$docvisits<-d$rdoctorvisits; d$srh<-d$rshlt
# Sample selection
sel <- d[!is.na(d$ragey_b)&d$ragey_b>=65 & !is.na(d$rproxy)&d$rproxy==0,]
vars <- c("lonely","female","marital","srh","chronic_n","grossmotor","finemotor","homecare","docvisits")
s <- sel[complete.cases(sel[,vars]),]
cat("FINAL analytic N =", nrow(s), "\n")
cat("lonely:", sum(s$lonely==1), " (", round(100*mean(s$lonely),1), "%)\n\n")

# Reported Table 5 final model. Combine separated & divorced into "Separated/Divorced"
s$mar_cat <- NA
s$mar_cat[s$marital==1]<-"Married"
s$mar_cat[s$marital==2]<-"SpouseAbsent"
s$mar_cat[s$marital==3]<-"Partnered"
s$mar_cat[s$marital==4]<-"SepDiv"
s$mar_cat[s$marital==5]<-"SepDiv"
s$mar_cat[s$marital==6]<-"Widowed"
s$mar_cat[s$marital==7]<-"NeverMarried"
s$srh_cat <- factor(s$srh, levels=1:5, labels=c("Excellent","VeryGood","Good","Fair","Poor"))

m <- glm(lonely ~ srh_cat + chronic_n + grossmotor + finemotor + factor(mar_cat),
         data=s, family=binomial)
cat("=== FINAL MODEL (reported Table 5) n=", nrow(s), " ===\n")
co <- summary(m)$coefficients
ci <- confint(m)
for (nm in rownames(co)) {
  b <- co[nm,1]; se <- co[nm,2]; p <- co[nm,4]; or <- exp(b)
  lo <- exp(ci[nm,1]); hi <- exp(ci[nm,2])
  cat(sprintf("%-28s B=%7.4f SE=%6.4f OR=%6.3f [%6.3f,%6.3f] p=%.4f\n", nm, b, se, or, lo, hi, p))
}
cat("\n--- Deviance / fit ---\n")
cat("null deviance:", round(m$null.deviance,2), " residual deviance:", round(m$deviance,2), "\n")
cat("2LL diff:", round(m$null.deviance - m$deviance,2), "\n")
cat("McFadden R2:", round(1 - m$deviance/m$null.deviance,3), "\n")
