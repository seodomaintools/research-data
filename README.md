# SEODomainTools Research Data

The numbers behind our reports on how the most-used websites are set up. Every figure comes from our own checks.

| Report | Checked | Data | Read It |
|---|---|---|---|
| Home Page SEO | 2026-12-21 | [CSV](data/home-pages-2026-12.csv), [JSON](data/home-pages-2026-12.json) | [Report](https://seodomaintools.com/research/home-pages/) |
| AI Crawler Rules | 2026-11-19 | [CSV](data/ai-crawlers-2026-11.csv), [JSON](data/ai-crawlers-2026-11.json) | [Report](https://seodomaintools.com/research/ai-crawlers/) |
| Domain Health | 2026-11-05 | [CSV](data/domain-health-2026-11.csv), [JSON](data/domain-health-2026-11.json) | [Report](https://seodomaintools.com/research/domain-health/) |

## What We Found

### Which AI Crawlers Get Blocked

Share of the 6,502 sites with a readable robots.txt answer that keep each crawler off the whole site.

| Crawler | Run By | Used For | Sites Blocking It |
|---|---|---|---|
| CCBot | Common Crawl | Public web archive, widely used to train AI | 17.5% |
| Bytespider | ByteDance | AI training | 17.5% |
| GPTBot | OpenAI | AI training | 16.7% |
| ClaudeBot | Anthropic | AI training | 16.0% |
| Google-Extended | Google | Controls use in Gemini, not Google Search | 14.3% |
| PerplexityBot | Perplexity | AI search | 9.8% |
| OAI-SearchBot | OpenAI | ChatGPT search | 6.8% |
| Googlebot | Google | Google Search | 2.2% |

Sites block training crawlers about twice as often as the ones that power AI search. Of the 7,849 sites we could ask for an llms.txt file, 12.0% have one.

### Email and Domain Security

| Check | Share | Measured On |
|---|---|---|
| DMARC set to reject | 35.5% | Domains that receive mail |
| DMARC set to quarantine | 25.8% | Domains that receive mail |
| DMARC set to monitor only (`p=none`) | 21.4% | Domains that receive mail |
| No DMARC record | 17.1% | Domains that receive mail |
| No SPF record | 6.8% | Domains that receive mail |
| No DMARC record | 75.0% | Domains that don't receive mail |
| DNSSEC turned on | 10.5% | All domains checked |
| CAA record present | 20.7% | Domains whose CAA lookup answered |

### Home Page SEO

| Check | Share of Home Pages |
|---|---|
| No meta description | 11.1% |
| Title longer than 60 characters | 22.6% |
| Exactly one H1 heading | 65.1% |
| No H1 heading | 23.9% |
| No canonical tag | 22.2% |
| Any structured data | 54.6% |
| Social sharing image set | 62.8% |
| All the basics in place* | 33.7% |

*A title of 60 characters or fewer, a description of 50 or more, one H1, a canonical tag pointing to the page itself, a mobile viewport and a language set.

## How to Read the Files

In the CSV files for Home Page SEO and Domain Health, each row is one measure: how many sites matched, how many it was measured on, and the percentage. The group changes from row to row. DMARC, for example, is measured only on domains that receive mail. In the AI crawler file, each row is one crawler.

## How the Checks Were Done

We started with the 10,000 most-used domains on the [Tranco list](https://tranco-list.eu/), list K9YYW. The list belongs to its authors, so it isn't copied here.

`scripts/` has the two scripts behind the Home Page SEO report. The first makes one visit to each home page and skips sites whose robots.txt keeps all crawlers out. The second adds up the results. To run them, save your list as `domains.csv` with one `rank,domain` pair per line:

```
pip install aiohttp
python3 scripts/homepage-scan.py 10000 out.jsonl
python3 scripts/homepage-report.py out.jsonl 2026-12-21
```

Before you run the scan, change the `UA` line so sites can see who is visiting and how to reach you.

Known limits: many domains on the list serve apps or infrastructure and have no home page, and some sites turn automated visits away. Those are left out of the percentages, which describe the pages we could read.

## Using the Data

The data is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can copy it, chart it and publish it, including for paid work, as long as you **credit SEODomainTools with a link to the report you used**. For example:

> Source: [SEODomainTools Home Page Report](https://seodomaintools.com/research/home-pages/), CC BY 4.0

Say so if you changed the numbers. The scripts are under the MIT License.

## Found a Mistake?

Open an issue with the file name and the figure. We fix mistakes and say what changed.
