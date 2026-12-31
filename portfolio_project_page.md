# Life Was Better Back When Things Were Worse

**A data journalism investigation into 30 years of American living standards — and why the answer to "was life better in 1996?" depends entirely on where you live.**

---

## TL;DR

National averages tell a story of genuine progress: crime down 65%, life expectancy up, more education, more income. The opioid epidemic killed more Americans in 2022 than all violent crime combined — concentrated in the same rural and Appalachian communities where life expectancy has *declined* since 1996. The paradox is real, and geographic.

---

## Project Links

| Resource | Link |
|----------|------|
| **Full Publication** | [johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/) |
| Analysis | [/reports/analysis.html](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/reports/analysis.html) |
| Data Sources | [/reports/data.html](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/reports/data.html) |
| Methods | [/reports/methods.html](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/reports/methods.html) |
| GitHub Repository | [github.com/johbry17/Life-Was-Better-Back-When-Things-Were-Worse](https://github.com/johbry17/Life-Was-Better-Back-When-Things-Were-Worse) |

---

## Project Overview

The question "was life better 30 years ago?" sounds like setup for a nostalgia argument. The data gives a more interesting answer.

This project tracks 15+ indicators across six dimensions of American life — safety, health, economic conditions, education, subjective well-being, and geography — comparing 1996 with the most recent available data. The research design is strictly descriptive: the goal is to discover what changed, for whom, and where.

**What genuinely improved:** Violent victimization fell 65% — one of the most dramatic improvements in any social indicator in recent American history. Life expectancy rose 2.3 years nationally. Education, income, and poverty all showed real gains. These are not marginal differences, and they're not explained by measurement changes.

**The critical counternarrative:** Drug overdose deaths increased more than fivefold from 1999 to 2022, reaching over 110,000 deaths annually at peak. This is the worst drug mortality epidemic in American history, and it happened not everywhere but in specific places: Appalachia, the rural Midwest, the rural Southwest. Those are the same places where 13 states now have *lower* life expectancy than they did in 1996. For West Virginia, the national improvement of 2.3 years exists in a different country. The state's life expectancy fell 2.4 years.

**The well-being paradox:** Alongside material improvements, social trust fell from 34% to 25% (a half-century decline that continues), happiness declined modestly, and the United States fell from 11th to 23rd in the World Happiness Report. Meanwhile, healthcare now absorbs 17.6% of GDP versus 13.3% in 1996, growing three times faster than household income. Americans work 460+ more hours per year than Germans.

The research is fully reproducible from publicly available sources: BJS NCVS, CDC WONDER, CMS National Health Expenditure Accounts, NORC GSS, US Mortality Database, Census Bureau CPS/ACS/SAIPE, BLS/FRED, and OECD. All acquisition and processing scripts are open source.

---

## Gallery

**State life expectancy change, 1996–2022** — The map the national average hides. Thirteen states declined; the losses cluster in Appalachia and the rural Midwest, overlapping with the worst of the opioid epidemic.

![State life expectancy change map](reports/figures/light/state_le_change_map.png)

---

**Deaths of despair, 1999–2024** — Drug overdose deaths rose from 6/100k to 32.6/100k, a greater-than-fivefold increase in a generation. Violent crime fell over the same period.

![Deaths of despair trend](reports/figures/light/deaths_of_despair.png)

---

**Violent victimization, 1993–2023** — The 65% decline from 1996 to 2023 is real, survey-based, and not explained by changes in reporting behavior.

![Violent crime NCVS trend](reports/figures/light/violent_crime_ncvs.png)

---

**Happiness and social trust, 1972–2024** — Both have trended down across the period. Social trust's half-century decline is one of the most robust findings in American social science.

![Happiness and trust GSS](reports/figures/light/happiness_trust.png)

---

**Healthcare spending as % of GDP, 1960–2025** — From 5% (1960) to 13.3% (1996) to 17.6% (2023). Healthcare's growing share of the economy helps explain why rising incomes haven't felt like rising prosperity for many households.

![Healthcare spending % GDP](reports/figures/light/healthcare_spending.png)

---

## References

| Resource | URL |
|----------|-----|
| BJS National Crime Victimization Survey | https://bjs.ojp.gov/data-collection/ncvs |
| CDC WONDER Multiple Cause of Death | https://wonder.cdc.gov/mcd.html |
| CMS National Health Expenditure Accounts | https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data |
| US Mortality Database (USMDB) | https://usa.demog.berkeley.edu/mortality/ |
| NORC General Social Survey | https://gss.norc.org/ |
| Census Bureau CPS / ACS / SAIPE | https://www.census.gov/data.html |
| IPUMS CPS Food Security Supplement | https://cps.ipums.org/cps/ |
| World Happiness Report 2026 | https://worldhappiness.report/ |
| BLS / FRED series AWHNONAG, CEU0500000007 | https://fred.stlouisfed.org/ |
| OECD Average Annual Hours Worked | https://stats.oecd.org/ |
| Quarto (publication framework) | https://quarto.org/ |
| Plotly (visualization) | https://plotly.com/python/ |
