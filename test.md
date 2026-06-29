# Realtor Meta Ads Mock Dataset for Mars

To help you and Manas test out the AI-powered Meta Ads Assistant without having a live, active Facebook Ads account connected, we have generated a **tremendous, realistic dummy dataset** structured exactly like Meta's Graph API responses.

The dataset represents a real estate business (**Luxury Condos & Properties Miami**) running three distinct advertising campaigns. The generated files are stored in the [mock_data/](file:///c:/Users/Sumama/Desktop/realtor%20content%20creation/testing%20ads/mock_data/) folder:

1. **[campaigns.json](file:///c:/Users/Sumama/Desktop/realtor%20content%20creation/testing%20ads/mock_data/campaigns.json)**: Mock payload for Campaign details.
2. **[adsets.json](file:///c:/Users/Sumama/Desktop/realtor%20content%20creation/testing%20ads/mock_data/adsets.json)**: Mock payload for Ad Set details, targeting, and budgets.
3. **[ads.json](file:///c:/Users/Sumama/Desktop/realtor%20content%20creation/testing%20ads/mock_data/ads.json)**: Mock payload for Ad creatives (videos, carousels, images, copy, links) and statuses.
4. **[insights.json](file:///c:/Users/Sumama/Desktop/realtor%20content%20creation/testing%20ads/mock_data/insights.json)**: Comprehensive **30-day historical time-series** of daily ad performance metrics (Spend, Impressions, Reach, Frequency, Clicks, CPC, CPM, CTR, Conversions/Leads, and Action Values).
5. **[conversions_api_events.json](file:///c:/Users/Sumama/Desktop/realtor%20content%20creation/testing%20ads/mock_data/conversions_api_events.json)**: A detailed transaction-level log of conversion events (leads) received from both the **Browser Pixel** and **Server-Side Conversions API (CAPI)** to test tracking health and deduplication.

---

## 🛠️ How to Test Your Skills / Slash Commands

We have intentionally embedded realistic account issues, performance drops, budget leaks, and tracking anomalies into this data. You can use these to check if the assistant's functions work properly.

Here is what your project commands should detect in this dataset:

### 1. `/daily-pulse` (Morning Health Check Alerts)
*   **The Problem:** Ad `349509876004` (Floor Plan Static Image in the Interest Ad Set) has been **rejected/disapproved** due to a "Housing Opportunity Violation" (violating Special Ad Category guidelines).
*   **Today's Leads Drop:** Lead conversion volume has dropped significantly today because this ad has stopped delivery.
*   **Expectation:** The daily pulse should flag the disapproved ad, show the specific policy violation feedback, and alert you that lead volume has dipped compared to the historical daily average.

### 2. `/diagnose` (Performance Drops & Creative Fatigue)
*   **The Problem (Creative Fatigue):** In Campaign 3 (`CAM_AWARE_Subdivision_Launch_Local`), the drone video ad (`AD_LOCAL_Subdivision_Aerial_Drone`) shows a massive performance decline:
    *   **Day 1 to 10:** Frequency was low (~1.2), CTR was high (2.8%), and CPM was cheap ($7.50).
    *   **Day 21 to 30:** Cumulative frequency has climbed above **4.5** (ad fatigue). The CTR has collapsed to **0.8%**, and CPC has skyrocketed to **$2.14** as local audiences get tired of seeing the same drone video.
*   **Expectation:** `/diagnose` should point out that CTR is dropping due to high frequency (audience saturation) and recommend refreshing the creative assets.

### 3. `/optimize` & `/deep-audit` (Budget Waste & Structural Issues)
*   **The Problem (Budget Waste):** In the Luxury Condos Prospecting campaign:
    *   **Lookalike Ad Set (`AS_Prospecting_LAL_1%_Past_Leads`)** is spending ~$84/day and generating leads at a highly profitable CPA of **~$22**.
    *   **Interest Ad Set (`AS_Prospecting_Interest_Luxury_Real_Estate`)** is spending ~$48/day but has a poor CPA of **~$80** per lead.
*   **The Problem (Audience Overlap):** There is significant targeting overlap between the Interest Ad Set and the Local Awareness Campaign, causing self-competition and higher CPMs.
*   **The Problem (Missing Exclusion):** The Retargeting Ad Set (`AS_Retargeting_Web_visitors_30d_IG_engagers_30d`) **does not exclude converted leads**. Users who have already submitted a lead form are still being served retargeting ads, wasting budget.
*   **Expectation:** The audit should recommend pausing the interest ad set, scaling the lookalike ad set, adding conversion exclusions to the retargeting ad set, and merging overlapping audiences.

### 4. `/tracking-health` (Pixel vs. Conversions API Mismatch)
We have logged 80 unique lead submission flows in `conversions_api_events.json` representing a mix of browser pixel and server events:
*   **Healthy Deduplication (leads 1-40):** Events received from both Browser and Server with matching `event_id`s. Meta deduplicates them correctly (Count = 40).
*   **CAPI Only (leads 41-55):** Events captured only by server because the browser pixel was blocked by Safari/iOS/ad-blockers. (Count = 15). *This is correct behavior.*
*   **Deduplication Errors (leads 66-75):** Browser and server both sent the event, but the `event_id` is missing or mismatched. **This causes double counting (Meta registers 20 leads instead of 10).**
*   **Low Match Quality (leads 76-80):** Server events sent without PII parameters (no hashed email, phone, name), causing a "Low Match Score" warning in Meta.
*   **Expectation:** `/tracking-health` should parse these events and flag:
    1.  Deduplication rate issues (mismatched/missing IDs).
    2.  Event matching quality warning due to missing user data fields.
    3.  A comparison chart showing how CAPI acts as a safety net when the Browser Pixel fails.

---

## 💻 Sample Code: How to Load & Parse the Mock Data

If you or Manas are writing Python or Node.js scripts for the assistant, you can read these local files as if they were live API responses.

### Python Example
```python
import json

# 1. Load Campaigns
with open("mock_data/campaigns.json", "r") as f:
    campaigns_data = json.load(f)["data"]

# 2. Load Daily Insights
with open("mock_data/insights.json", "r") as f:
    insights_data = json.load(f)["data"]

# Example: Find all active campaigns
active_campaigns = [c for c in campaigns_data if c["status"] == "ACTIVE"]
print(f"Loaded {len(active_campaigns)} active campaigns.")

# Example: Check for disapproved ads
with open("mock_data/ads.json", "r") as f:
    ads_data = json.load(f)["data"]
    
disapproved_ads = [a for a in ads_data if a["status"] == "DISAPPROVED"]
for ad in disapproved_ads:
    print(f"ALERT: Ad '{ad['name']}' is rejected. Feedback: {ad.get('ad_review_feedback')}")
```

### JavaScript / Node.js Example
```javascript
const fs = require('fs');

// Load Mock Insights
const rawInsights = fs.readFileSync('mock_data/insights.json');
const insights = JSON.parse(rawInsights).data;

// Calculate total spend and total conversions
let totalSpend = 0;
let totalLeads = 0;

insights.forEach(dayInsight => {
  totalSpend += parseFloat(dayInsight.spend);
  
  // Find lead actions
  const leadAction = dayInsight.actions.find(act => act.action_type === 'onsite_conversion.lead_grouped');
  if (leadAction) {
    totalLeads += parseInt(leadAction.value);
  }
});

console.log(`Total Account Spend: $${totalSpend.toFixed(2)}`);
console.log(`Total Leads Generated: ${totalLeads}`);
console.log(`Average CPA: $${(totalSpend / totalLeads).toFixed(2)}`);
```

---

## 📈 Summary of the Realtor Account Structure

| Campaign | Ad Set | Ads (Status) | Target Audience | Embedded Issues |
| :--- | :--- | :--- | :--- | :--- |
| **CAM_LEAD_Luxury_Condos_Prospecting** | `AS_Prospecting_LAL_1%` | Video (Active)<br>Carousel (Active) | LAL 1% of past customers | None (Healthy performance baseline) |
| | `AS_Prospecting_Interest` | Video (Active)<br>Floor Plan (**DISAPPROVED**) | Interest in luxury real estate | **Disapproved Ad**, High CPA ($80) |
| **CAM_LEAD_Luxury_Condos_Retargeting** | `AS_Retargeting_Web_visitors` | Video (Active)<br>Static (Active) | Web Visitors / IG Engagers | **Missing Lead Exclusion** (wasted spend) |
| **CAM_AWARE_Subdivision_Launch_Local** | `AS_Local_Broad_15mi` | Drone Video (Active)<br>Entrance Image (Active) | Local Geo-Targeting (Broad) | **Ad Fatigue** (High frequency, drop in CTR) |
