# <img src="img/ic-chart.svg" width="42" alt=""> How the Most-Used Websites Are Set Up

We checked the 10,000 most-used domains to see what they really do about AI crawlers, fake email and basic SEO. These are the results, free to use with credit.

**The short version:**

- <img src="img/ic-robot.svg" width="20" alt=""> **16.7%** of sites block GPTBot, OpenAI's training crawler (1,085 of 6,502 sites)
- <img src="img/ic-mail.svg" width="20" alt=""> **61.3%** of domains that receive mail enforce DMARC (4,492 of 7,325)
- <img src="img/ic-page.svg" width="20" alt=""> **33.7%** of home pages have six SEO basics in place

## <img src="img/ic-compass.svg" width="28" alt=""> Why We Made This

People quote numbers like "half the web blocks AI" with no source, or one that's years old. We wanted figures with a date, a count and a method, so you can see exactly what was measured. Each percentage here says what it's a percentage of.

## <img src="img/ic-robot.svg" width="28" alt=""> Which AI Crawlers Get Blocked

Share of the 6,502 sites with a readable robots.txt answer that keep each crawler off the whole site. Bars run from 0 to 25%. Checked November 19, 2026.

| Crawler | Run By | Used For | Blocked By | |
|---|---|---|---:|---|
| CCBot | Common Crawl | Public web archive, widely used to train AI | 17.5% | <img src="img/bar-a-ccbot.svg" width="130" alt=""> |
| Bytespider | ByteDance | AI training | 17.5% | <img src="img/bar-a-bytespider.svg" width="130" alt=""> |
| GPTBot | OpenAI | AI training | 16.7% | <img src="img/bar-a-gptbot.svg" width="130" alt=""> |
| ClaudeBot | Anthropic | AI training | 16.0% | <img src="img/bar-a-claudebot.svg" width="130" alt=""> |
| Google-Extended | Google | Controls use in Gemini, not Google Search | 14.3% | <img src="img/bar-a-google-extended.svg" width="130" alt=""> |
| PerplexityBot | Perplexity | AI search | 9.8% | <img src="img/bar-a-perplexitybot.svg" width="130" alt=""> |
| OAI-SearchBot | OpenAI | ChatGPT search | 6.8% | <img src="img/bar-a-oai-searchbot.svg" width="130" alt=""> |
| Googlebot | Google | Google Search | 2.2% | <img src="img/bar-a-googlebot.svg" width="130" alt=""> |

**What it means:** sites tell training and search apart. OpenAI's training crawler is blocked more than twice as often as its search crawler. Of the 7,849 sites we could ask for an llms.txt file, 12.0% have one.

[See all the crawlers and how the rules differ](https://seodomaintools.com/research/ai-crawlers/)

## <img src="img/ic-mail.svg" width="28" alt=""> Can Someone Fake Their Email?

DMARC tells other mail servers what to do with messages that pretend to be from your domain. Checked November 5, 2026.

| Setup | Measured On | Share | |
|---|---|---:|---|
| DMARC: reject fakes | Domains that receive mail | 35.5% | <img src="img/bar-d-reject.svg" width="130" alt=""> |
| DMARC: send fakes to spam | Domains that receive mail | 25.8% | <img src="img/bar-d-quarantine.svg" width="130" alt=""> |
| DMARC: only watch (`p=none`) | Domains that receive mail | 21.4% | <img src="img/bar-d-none.svg" width="130" alt=""> |
| No DMARC record | Domains that receive mail | 17.1% | <img src="img/bar-d-missing.svg" width="130" alt=""> |
| No SPF record | Domains that receive mail | 6.8% | <img src="img/bar-d-spf-missing.svg" width="130" alt=""> |
| No DMARC record | Domains that don't receive mail | 75.0% | <img src="img/bar-d-silent-no-dmarc.svg" width="130" alt=""> |
| DNSSEC turned on | All domains checked | 10.5% | <img src="img/bar-d-dnssec.svg" width="130" alt=""> |
| CAA record present | Domains whose CAA lookup answered | 20.7% | <img src="img/bar-d-caa.svg" width="130" alt=""> |

**What it means:** most big mail domains now act on fakes. The weak spot is domains that don't use email at all. They can still be faked, and most of them have no DMARC record.

[Read the domain health report](https://seodomaintools.com/research/domain-health/)

## <img src="img/ic-page.svg" width="28" alt=""> What Home Pages Get Wrong

Measured on the 4,031 home pages we could read. Checked December 21, 2026.

| On the Home Page | Share | |
|---|---:|---|
| No meta description | 11.1% | <img src="img/bar-h-desc-missing.svg" width="130" alt=""> |
| Title longer than 60 characters | 22.6% | <img src="img/bar-h-title-over60.svg" width="130" alt=""> |
| Exactly one H1 heading | 65.1% | <img src="img/bar-h-h1-one.svg" width="130" alt=""> |
| No H1 heading | 23.9% | <img src="img/bar-h-h1-none.svg" width="130" alt=""> |
| No canonical tag | 22.2% | <img src="img/bar-h-canon-none.svg" width="130" alt=""> |
| Any structured data | 54.6% | <img src="img/bar-h-ld-any.svg" width="130" alt=""> |
| Social sharing image set | 62.8% | <img src="img/bar-h-og-image.svg" width="130" alt=""> |
| All six basics in place | 33.7% | <img src="img/bar-h-all-basics.svg" width="130" alt=""> |

The six basics are a title of 60 characters or fewer, a description of 50 or more, one H1, a canonical tag pointing to the page itself, a mobile viewport and a language set.

**What it means:** being busy doesn't mean the basics are done. If your page has all six, it's ahead of about two thirds of these.

[Read the home page report](https://seodomaintools.com/research/home-pages/)

## <img src="img/ic-folder.svg" width="28" alt=""> The Files

| Topic | Checked | Files |
|---|---|---|
| AI crawler rules | November 19, 2026 | [CSV](data/ai-crawlers-2026-11.csv), [JSON](data/ai-crawlers-2026-11.json) |
| Domain and email security | November 5, 2026 | [CSV](data/domain-health-2026-11.csv), [JSON](data/domain-health-2026-11.json) |
| Home page SEO | December 21, 2026 | [CSV](data/home-pages-2026-12.csv), [JSON](data/home-pages-2026-12.json) |

In the crawler file, each row is one crawler. In the other two CSV files, each row is one measure: how many matched, how many it was measured on, and the percentage. These are totals. No single website is named with its result. The same numbers are [on Hugging Face](https://huggingface.co/datasets/seodomaintools/ai-crawler-blocking), ready to load in Python.

## <img src="img/ic-source.svg" width="28" alt=""> How We Checked

The domains are the top 10,000 on the [Tranco list](https://tranco-list.eu/), list K9YYW. The list belongs to its authors, so it isn't copied here.

`scripts/` has the two scripts behind the home page numbers. The first visits each home page once and skips any site whose robots.txt keeps all crawlers out. The second adds up the results. Save your own list as `domains.csv`, one `rank,domain` pair per line, then run:

```
pip install aiohttp
python3 scripts/homepage-scan.py 10000 out.jsonl
python3 scripts/homepage-report.py out.jsonl 2026-12-21
```

Change the `UA` line first, so sites can see who is visiting and how to reach you.

**What to keep in mind:** many of these domains run apps or infrastructure and have no home page, and some sites turn automated visits away. Those are left out. The numbers describe the busiest domains, so a small local site may look quite different. They're from the dates shown, not live.

## <img src="img/ic-scale.svg" width="28" alt=""> Using the Numbers

Copy them, chart them and publish them, including in paid work. The data is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), so please **credit SEODomainTools with a link to the report you used**, and say so if you changed anything. For example:

> Source: [SEODomainTools, AI Crawler Rules](https://seodomaintools.com/research/ai-crawlers/), November 2026, CC BY 4.0

The scripts are under the MIT License.

## <img src="img/ic-flag.svg" width="28" alt=""> See a Number That Looks Off?

Open an issue with the file name and the figure. We'll check it, fix it if it's wrong, and note what changed.
