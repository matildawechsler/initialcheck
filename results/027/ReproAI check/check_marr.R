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
cat("N =", nrow(s), " lonely =", sum(s$lonely==1), " not =", sum(s$lonely==0), "\n\n")

# Crosstab marital x lonely on the analytic sample
cat("=== REPRODUCED marital x lonely (analytic n=9055) ===\n")
tab <- table(s$marital, s$lonely)
print(tab)
cat("row totals:\n")
print(rowSums(tab))
cat("col totals: lonely=", sum(tab[,2]), " not=", sum(tab[,1]), " total=", sum(tab), "\n")
cat("chi2:", round(chisq.test(tab, correct=FALSE)$statistic,2), "\n")

# Also: what is the marital distribution among the NOT-lonely and lonely?
cat("\n=== marital NA count in analytic sample ===\n")
cat("NA in s$marital:", sum(is.na(s$marital)), "\n")

# Check rmstat NA before complete case: among age>=65 & proxy==0
cat("\n=== among age>=65&proxy==0 (n=", nrow(sel), "): missing in each ===\n")
for (v in c("lonely","female","marital","srh","chronic_n","grossmotor","finemotor","homecare","docvisits")) {
  cat(v, ":", sum(is.na(sel[[v]])), "\n")
}
