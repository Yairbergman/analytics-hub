# SOURCE — flaws.cloud CloudTrail logs (one calendar month)

## Dataset
- **Name:** flaws.cloud CloudTrail logs — public, anonymized AWS CloudTrail export ("flaws_cloudtrail_logs")
- **Publisher:** Scott Piper / Summit Route (AWS security consulting)
- **Announcement / documentation:** https://summitroute.com/blog/2020/10/09/public_dataset_of_cloudtrail_logs_from_flaws_cloud/
- **Direct download (no login/API key):** https://summitroute.com/downloads/flaws_cloudtrail_logs.tar (251,688,960 bytes, sha256 `f26c2b8da56bb00d695a57f00f86208117582b9216bb52424d68e718ca2a96aa`)
- **Download date:** 2026-12-21
- **What it is:** Real AWS CloudTrail management-event logs from the AWS account behind the flAWS security training site: 1,939,207 events, 2017-02-12 to 2020-10-07, 9,402 distinct (anonymized) source IPs, 1,242 distinct API calls. IPs, account IDs and access keys were consistently pseudonymized with Latacora's `wernicke` by the publisher; format-preserving (12-digit account IDs, `AKIA…` keys). This is **real** audit data from a real account — mostly one legitimate owner plus many internet attackers/scanners — not synthetic.

## License — read this
The publisher states the logs are released publicly "to advance research into AWS security". **No formal open-source / Creative Commons license is stated** on the post or in the tarball (the site footer carries a generic "Copyright © Summit Route"). So this is *publicly released, freely downloadable* data, but **not formally permissively licensed**. Use it for private practice; do not claim a license it doesn't have. For that reason the CSV is not committed with a license claim — re-create it from the source with the script below if you need it elsewhere.

## File in this pack
| File | Rows | Columns | Size |
|---|---|---|---|
| `data/flaws_cloudtrail_2019-03.csv` | **17,916** (one row per CloudTrail record as published) | **23** | 8,462,809 bytes (~8.07 MiB) |

CSV sha256: `0921016a24e0a834726b835780e1f702d7c7b60b9263988194cd04e58f3b39c6`

## Deterministic conversion (nothing else was done)
1. Extracted the 20 `flaws_cloudtrail_logs/*.json.gz` files (each `{"Records":[…]}`).
2. Kept **every** record whose `eventTime` starts with `2019-03` (2019-03-01T00:02:54Z → 2019-03-31T23:59:57Z, UTC). **No sampling, no row edits, no deduplication, no row filtering beyond the month.**
3. Flattened nested `userIdentity` into dotted columns; `requestParameters` kept as a compact JSON string (keys sorted); missing values are empty cells.
4. **Dropped columns** (to keep the file < ~8.5 MB): `responseElements`, `resources`, `additionalEventData`, `apiVersion`, `eventVersion`, `recipientAccountId`, `requestID`, `sharedEventID`, `vpcEndpointId`, `userIdentity.sessionContext.sessionIssuer.type`.
5. Why March 2019: it is a full month with a rich mix of IAM / STS / EC2 / S3 activity and a meaningful share of denied calls, and it avoids the August-2019 flood (~1.3 M brute-force events) that would dwarf everything else.

<details><summary>Exact conversion script (reproduce with <code>python3 convert.py 2019-03 flaws_cloudtrail_2019-03.csv</code> from the extracted tarball's parent dir)</summary>

```python
"""Deterministic conversion: flaws.cloud CloudTrail JSON.gz -> CSV, one contiguous calendar month, every event kept (no sampling)."""
import gzip, json, glob, csv, sys
MONTH=sys.argv[1]; OUT=sys.argv[2]
COLS = ["eventTime","eventSource","eventName","awsRegion","sourceIPAddress","userAgent",
 "errorCode","errorMessage","eventType","readOnly","eventID","requestParameters",
 "userIdentity.type","userIdentity.principalId","userIdentity.arn","userIdentity.accountId",
 "userIdentity.accessKeyId","userIdentity.userName","userIdentity.invokedBy",
 "userIdentity.sessionContext.attributes.mfaAuthenticated",
 "userIdentity.sessionContext.attributes.creationDate",
 "userIdentity.sessionContext.sessionIssuer.arn",
 "userIdentity.sessionContext.sessionIssuer.userName"]
def g(d,path):
    for p in path.split('.'):
        if not isinstance(d,dict): return None
        d=d.get(p)
    return d
n=0
with open(OUT,'w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow(COLS)
    for f in sorted(glob.glob('flaws_cloudtrail_logs/*.json.gz')):
        for rec in json.load(gzip.open(f))['Records']:
            if rec['eventTime'].startswith(MONTH):
                row=[]
                for c in COLS:
                    v=g(rec,c)
                    if c=="requestParameters" and v is not None: v=json.dumps(v,separators=(',',':'),sort_keys=True)
                    row.append('' if v is None else v)
                w.writerow(row); n+=1
print(MONTH,n)
```
</details>

## Columns (all read as text/object by default; times are UTC ISO-8601 strings)
| Column | Meaning |
|---|---|
| `eventTime` | When the API call happened (UTC, second resolution) |
| `eventSource` | AWS service endpoint, e.g. `ec2.amazonaws.com`, `iam.amazonaws.com` |
| `eventName` | The API action called |
| `awsRegion` | Region the call was made against |
| `sourceIPAddress` | Caller IP (pseudonymized) |
| `userAgent` | Client / SDK / tool string |
| `errorCode` | AWS error code if the call failed (empty = no error recorded) |
| `errorMessage` | Human-readable error text |
| `eventType` | `AwsApiCall` or `AwsConsoleSignIn` |
| `readOnly` | Only present on a few records; mostly empty in this export |
| `eventID` | CloudTrail event identifier |
| `requestParameters` | JSON string of the request's parameters (empty when none) |
| `userIdentity.type` | Caller kind: `IAMUser`, `AssumedRole`, `Root`, `AWSService`, … |
| `userIdentity.principalId` | Unique ID of the caller principal (pseudonymized) |
| `userIdentity.arn` | ARN of the caller |
| `userIdentity.accountId` | AWS account of the caller (pseudonymized) |
| `userIdentity.accessKeyId` | Access key used (pseudonymized) |
| `userIdentity.userName` | IAM user name when applicable |
| `userIdentity.invokedBy` | Service that made the call on a principal's behalf |
| `userIdentity.sessionContext.attributes.mfaAuthenticated` | Whether the (role) session was MFA-authenticated |
| `userIdentity.sessionContext.attributes.creationDate` | When the temporary session was created |
| `userIdentity.sessionContext.sessionIssuer.arn` | Role/user that issued the temporary session |
| `userIdentity.sessionContext.sessionIssuer.userName` | Name of that issuer |

## Honest limitations of the data
- One AWS account, ~one legitimate owner plus anonymous internet traffic — **not** a multi-customer SaaS product dataset and it has **no** access-request / approval / ticket / duration-of-access records. The scenario in `INTERVIEW_TASK.md` explicitly reframes it as a "raw audit-log feed" for that reason.
- Identities and IPs are pseudonymized; consistent within the file but not real.
- Only management events (no S3 object or Lambda data events). Several columns are sparse by design (they only exist for some identity types).
- The file is the raw export as published; no cleaning or dedup has been applied — validate it yourself.
