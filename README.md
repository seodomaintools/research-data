# SEODomainTools Research Data

The numbers behind our reports on how the most-used websites are set up. Every figure comes from our own checks.

| Report | Checked | Data | Read It |
|---|---|---|---|
| Home Page SEO | 2026-12-21 | [CSV](data/home-pages-2026-12.csv), [JSON](data/home-pages-2026-12.json) | [Report](https://seodomaintools.com/research/home-pages/) |
| AI Crawler Rules | 2026-11-19 | [CSV](data/ai-crawlers-2026-11.csv), [JSON](data/ai-crawlers-2026-11.json) | [Report](https://seodomaintools.com/research/ai-crawlers/) |
| Domain Health | 2026-11-05 | [CSV](data/domain-health-2026-11.csv), [JSON](data/domain-health-2026-11.json) | [Report](https://seodomaintools.com/research/domain-health/) |

## A Few of the Numbers

- **16.7%** of sites with a readable robots.txt answer block GPTBot (1,085 of 6,502).
- **61.3%** of domains that receive mail enforce DMARC (4,492 of 7,325).
- **11.1%** of home pages have no meta description (448 of 4,031).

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
