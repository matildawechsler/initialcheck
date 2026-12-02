

**************************************************************************
* Replication of Theeke (2009)
* Predictors of Loneliness in U.S. Adults Over Age Sixty-Five
* Stata 17
**************************************************************************
 
clear all
set more off
 
**************************************************************************
* LOAD DATA
**************************************************************************
 
use randhrs1992_2020v2.dta, clear
 
**************************************************************************
* SAMPLE SELECTION
**************************************************************************
 
* Age 65+
keep if ragey_b >= 65
 
* Exclude proxy respondents
keep if rproxy==0
 
**************************************************************************
* OUTCOME VARIABLE
**************************************************************************
 
* Lonely during much of past week (CESD loneliness item)
 
gen lonely = .
replace lonely = 1 if rcesd_lonely == 1
replace lonely = 0 if rcesd_lonely == 0
 
**************************************************************************
* DEMOGRAPHIC VARIABLES
**************************************************************************
 
* Sex
gen female = (ragender==2)
 
label define sexlbl 0 "Male" 1 "Female"
label values female sexlbl
 
*----------------------------------*----------------------------------*-
* Marital status
*--------------*--------------------------------------------------------
 
gen marital = .
 
replace marital = 1 if rmstat==1 /* married */
replace marital*= 2 if rmstat==2* /* married spouse absent */
replace marital = 3 if rmstat==3 /* partnered */
replace marital = 4 if rmstat==4 /* separated */
replace marital = 5 if rmstat==5 /* divorced */
replace marital = 6 if rmstat==7 /* widowed */
replace marital = 7 if rmstat==8 /* never married */
 
label define marlbl ///
1 "Married" ///
2 "Married spouse absent" ///
3 "Partnered" ///
4 "Separated" ///
5 "Divorced" ///
6 "Widowed" ///
7 "Never married"
 
label values marital marlbl
 
**************************************************************************
* SELF-REPORTED HEALTH
**************************************************************************
 
gen srh = rshlt
 
label define srhlbl ///
1 "Excellent" ///
2 "Very good" ///
3 "Good" ///
4 "Fair" ///
5 "Poor"
 
label values srh srhlbl
 
**************************************************************************
* CHRONIC ILLNESS COUNT
**************************************************************************
 
gen chronic_n = ///
rhighbp + ///
rdiab + ///
rcancer + ///
rlung + ///
rheart + ///
rstroke + ///
rarthr + ///
rpsyche
 
**************************************************************************
* GROSS MOTOR IMPAIRMENT
**************************************************************************
 
gen grossmotor = ///
radl_walk1blk + ///
radl_walksevblk + ///
radl_stairs1 + ///
radl_stairssev + ///
rassistdev
 
**************************************************************************
* FINE MOTOR IMPAIRMENT
**************************************************************************
 
gen finemotor = ///
radl_dress + ///
radl_eat + ///
radl_pickdime
 
**************************************************************************
* HOME CARE
**************************************************************************
 
gen homecare = (rhomecare == 1)
 
**************************************************************************
* PHYSICIAN CONTACTS
**************************************************************************
 
gen docvisits = rdoctorvisits
 
**************************************************************************
* COMPLETE CASE ANALYSIS
**************************************************************************
 
drop if missing(lonely,
female,
marital,
srh,
chronic_n,
grossmotor,
finemotor,
homecare,
docvisits)
 
**************************************************************************
* TABLE 1
**************************************************************************
 
tab female
tab marital
 
summ ragey_b
 
**************************************************************************
* TABLE 2
**************************************************************************
 
tab lonely
tab srh
tab homecare
 
tab chronic_n
tab grossmotor
tab finemotor
 
**************************************************************************
* TABLE 3 (CHI-SQUARE TESTS)
**************************************************************************
 
tab female lonely, chi2 row
 
tab marital lonely, chi2 row
 
tab srh lonely, chi2 row
 
tab homecare lonely, chi2 row
 
**************************************************************************
* TABLE 4 (MEAN COMPARISONS)
**************************************************************************
 
ttest ragey_b, by(lonely)
 
ttest chronic_n, by(lonely)
 
ttest grossmotor, by(lonely)
 
ttest finemotor, by(lonely)
 
ttest docvisits, by(lonely)
 
**************************************************************************
* VARIABLES ELIGIBLE FOR MULTIVARIABLE MODEL
**************************************************************************
 
logistic lonely i.female
logistic lonely i.marital
logistic lonely i.srh
logistic lonely c.ragey_b
logistic lonely c.chronic_n
logistic lonely c.grossmotor
logistic lonely c.finemotor
logistic lonely i.homecare
logistic lonely c.docvisits
 
**************************************************************************
* TABLE 5
*
* NOTE:
* Original Theeke paper used FORWARD STEPWISE logistic regression.
* Entry criterion = p < .05
* Investigators later relaxed to p < .15
*
* Manuscript currently states p < .19, which appears to confuse
* variable entry with the classification cutoff of .19.
**************************************************************************
 
stepwise, pe(.05) pr(.15): ///
logistic lonely ///
i.female ///
i.marital ///
i.srh ///
c.ragey_b ///
c.chronic_n ///
c.grossmotor ///
c.finemotor ///
i.homecare ///
c.docvisits
 
**************************************************************************
* ODDS RATIOS
**************************************************************************
 
logistic, or
 
**************************************************************************
* HOSMER-LEMESHOW TEST
**************************************************************************
 
estat gof, group(10)
 
**************************************************************************
* CLASSIFICATION
**************************************************************************
 
predict phat
 
gen pred_lonely = (phat >= .19)
 
tab lonely pred_lonely
 
**************************************************************************
* MODEL CHI-SQUARE
**************************************************************************
 
estat ic
 
**************************************************************************
* END
**************************************************************************
 
 
 
**************************************************************************
* effect sizes
**************************************************************************
* Analysis	Effect Size
* Chi-square tests	Cramér's V
* Logistic regression	Odds Ratios (95% CI)
* Model performance	Sensitivity, Specificity, Accuracy, AUC
* Model fit	Nagelkerke R²


*For categorical predictors (sex, marital status, self-rated health, home care), report:
*•	χ²
*•	p-value
*•	Cramér's V (preferred effect size)

*Stata
******************************************************************
* SEX x LONELINESS
******************************************************************
 
tab female lonely, chi2 expected
 
tab2xl female lonely using sex_lonely.xlsx, replace
 
quietly tab female lonely, chi2
local chi2 = r(chi2)
local N = r(N)
 
local v = sqrt(`chi2'/(`N'*1))
 
display "Cramers V = " %5.3f `v'
For general tables:
Stata
capture program drop cramersv
program define cramersv
syntax varlist(min=2 max=2)
 
quietly tab `1' `2', chi2
 
local chi2 = r(chi2)
local N = r(N)
local rdim = r(r)
local cdim = r(c)
 
local k = min(`rdim'-1, `cdim'-1)
 
local V = sqrt(`chi2'/(`N'*`k'))
 
di "Chi-square = " %6.3f `chi2'
di "Cramer's V = " %6.3f `V'
end
Example:
Stata
cramersv female lonely
cramersv marital lonely
cramersv srh lonely
cramersv homecare lonely
Interpretation:
V	Effect
0.10	small
0.30	medium
0.50	large
 

*Continuous variables: Cohen's d
For:
•	age
•	chronic illness count
•	gross motor impairment
•	fine motor impairment
•	physician visits
report:
•	mean (SD)
•	t statistic
•	p value
•	Cohen's d
Stata
******************************************************************
* AGE
******************************************************************
 
ttest ragey_b, by(lonely)
 
quietly summarize ragey_b if lonely==0
local m0 = r(mean)
local sd0 = r(sd)
local n0 = r(N)
 
quietly summarize ragey_b if lonely==1
local m1 = r(mean)
local sd1 = r(sd)
local n1 = r(N)
 
local sp = sqrt(((`n0'-1)*`sd0'^2 + ///
(`n1'-1)*`sd1'^2) / ///
(`n0'+`n1'-2))
 
local d = (`m1'-`m0')/`sp'
 
display "Cohen's d = " %5.3f `d'
Reusable program:
Stata
capture program drop cohend
program define cohend
 
syntax varname , BY(varname)
 
quietly summarize `varlist' if `by'==0
local m0 = r(mean)
local sd0 = r(sd)
local n0 = r(N)
 
quietly summarize `varlist' if `by'==1
local m1 = r(mean)
local sd1 = r(sd)
local n1 = r(N)
 
local sp = sqrt(((`n0'-1)*`sd0'^2 + ///
(`n1'-1)*`sd1'^2)/ ///
(`n0'+`n1'-2))
 
local d = (`m1'-`m0')/`sp'
 
ttest `varlist', by(`by')
 
di "Cohen's d = " %6.3f `d'
 
end
 
Usage:
Stata
cohend ragey_b, by(lonely)
cohend chronic_n, by(lonely)
cohend grossmotor, by(lonely)
cohend finemotor, by(lonely)
cohend docvisits, by(lonely)
Interpretation:
d	Effect
0.20	small
0.50	medium
0.80	large
 

Logistic regression: Odds Ratios with 95% CIs
The logistic model already reports the appropriate effect size:
Stata
logistic lonely ///
i.female ///
i.marital ///
i.srh ///
c.ragey_b ///
c.chronic_n ///
c.grossmotor ///
c.finemotor ///
i.homecare ///
c.docvisits, or
Be sure to report:
•	OR
•	95% CI
•	p-value
 
Add pseudo-R² measures
The original paper focused heavily on classification accuracy, but modern reporting should also include model effect size estimates:
Stata
fitstat
or
Stata
estat ic
after installing Long & Freese:
Stata
ssc install spost13_ado
This yields:
•	McFadden R²
•	Cox-Snell R²
•	Nagelkerke R²
*Report Nagelkerke R² because it is most familiar to health and social-science audiences.
 
*Classification performance
Because the manuscript emphasizes the original paper's 0.19 probability cutoff, I would also report:
Stata
predict phat
 
gen pred_lonely = (phat >= .19)
 
tab lonely pred_lonely
and calculate
Stata
estat classification
to obtain:
•	sensitivity
•	specificity
•	positive predictive value
•	negative predictive value
•	overall classification accuracy
 
 

