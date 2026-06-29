import os
import json
import random
from datetime import datetime, timedelta

# Create mock_data directory if it doesn't exist
os.makedirs("mock_data", exist_ok=True)

# Set random seed for reproducibility
random.seed(42)

# --- CONFIGURATION & TIME WINDOW ---
AD_ACCOUNT_ID = "act_20485918230948"
PIXEL_ID = "9876543210987"
DAYS = 30
end_date = datetime.now()
start_date = end_date - timedelta(days=DAYS)

# --- 1. GENERATE CAMPAIGNS ---
campaigns = [
    {
        "id": "12020987654321",
        "account_id": AD_ACCOUNT_ID,
        "name": "CAM_LEAD_Luxury_Condos_Prospecting",
        "status": "ACTIVE",
        "objective": "OUTCOMES",
        "buying_type": "AUCTION",
        "daily_budget": "200.00", # $200/day
        "lifetime_budget": "0",
        "start_time": (start_date - timedelta(days=5)).strftime("%Y-%m-%dT%H:%M:%S%z"),
        "stop_time": None,
        "created_time": (start_date - timedelta(days=5)).strftime("%Y-%m-%dT%H:%M:%S%z")
    },
    {
        "id": "12020987654322",
        "account_id": AD_ACCOUNT_ID,
        "name": "CAM_LEAD_Luxury_Condos_Retargeting",
        "status": "ACTIVE",
        "objective": "OUTCOMES",
        "buying_type": "AUCTION",
        "daily_budget": "50.00", # $50/day
        "lifetime_budget": "0",
        "start_time": start_date.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "stop_time": None,
        "created_time": start_date.strftime("%Y-%m-%dT%H:%M:%S%z")
    },
    {
        "id": "12020987654323",
        "account_id": AD_ACCOUNT_ID,
        "name": "CAM_AWARE_Subdivision_Launch_Local",
        "status": "ACTIVE",
        "objective": "OUTSTANDING_REACH", # Awareness/Reach
        "buying_type": "AUCTION",
        "daily_budget": "100.00", # $100/day
        "lifetime_budget": "0",
        "start_time": (start_date - timedelta(days=10)).strftime("%Y-%m-%dT%H:%M:%S%z"),
        "stop_time": None,
        "created_time": (start_date - timedelta(days=10)).strftime("%Y-%m-%dT%H:%M:%S%z")
    }
]

# --- 2. GENERATE AD SETS ---
ad_sets = [
    # Campaign 1 Ad Sets
    {
        "id": "23850987654301",
        "campaign_id": "12020987654321",
        "name": "AS_Prospecting_LAL_1%_Past_Leads",
        "status": "ACTIVE",
        "optimization_goal": "LEADS",
        "billing_event": "IMPRESSIONS",
        "bid_strategy": "LOWEST_COST_WITH_BID_CAP",
        "daily_budget": "120.00",
        "targeting": {
            "geo_locations": {"countries": ["US"]},
            "age_min": 30,
            "age_max": 55,
            "genders": [1, 2],
            "custom_audiences": [{"id": "8765432101", "name": "LAL (US, 1%) - Leads 180 Days"}]
        },
        "promoted_object": {"pixel_id": PIXEL_ID, "custom_event_type": "LEAD"}
    },
    {
        "id": "23850987654302",
        "campaign_id": "12020987654321",
        "name": "AS_Prospecting_Interest_Luxury_Real_Estate",
        "status": "ACTIVE",
        "optimization_goal": "LEADS",
        "billing_event": "IMPRESSIONS",
        "bid_strategy": "LOWEST_COST_WITHOUT_CAP",
        "daily_budget": "80.00",
        "targeting": {
            "geo_locations": {"countries": ["US"]},
            "age_min": 30,
            "age_max": 55,
            "genders": [1, 2],
            "flexible_spec": [{
                "interests": [
                    {"id": "6003138805904", "name": "Luxury real estate"},
                    {"id": "6003270914041", "name": "Property investment"},
                    {"id": "6002930419302", "name": "Real estate investment"}
                ]
            }]
        },
        "promoted_object": {"pixel_id": PIXEL_ID, "custom_event_type": "LEAD"}
    },
    # Campaign 2 Ad Sets
    {
        "id": "23850987654303",
        "campaign_id": "12020987654322",
        "name": "AS_Retargeting_Web_visitors_30d_IG_engagers_30d",
        "status": "ACTIVE",
        "optimization_goal": "LEADS",
        "billing_event": "IMPRESSIONS",
        "bid_strategy": "LOWEST_COST_WITHOUT_CAP",
        "daily_budget": "50.00",
        "targeting": {
            "geo_locations": {"countries": ["US"]},
            "custom_audiences": [
                {"id": "8765432102", "name": "Website Visitors - 30 Days"},
                {"id": "8765432103", "name": "Instagram Page Engagers - 30 Days"}
            ],
            # WARNING/AUDIT FINDING: Missing exclusion of past leads, meaning lead converted users will continue to see retargeting ads!
            "exclusions": {}
        },
        "promoted_object": {"pixel_id": PIXEL_ID, "custom_event_type": "LEAD"}
    },
    # Campaign 3 Ad Sets
    {
        "id": "23850987654304",
        "campaign_id": "12020987654323",
        "name": "AS_Local_Broad_15mi_Radius",
        "status": "ACTIVE",
        "optimization_goal": "REACH",
        "billing_event": "IMPRESSIONS",
        "bid_strategy": "LOWEST_COST_WITHOUT_CAP",
        "daily_budget": "100.00",
        "targeting": {
            "geo_locations": {
                "location_types": ["recent", "home"],
                "custom_locations": [{"latitude": 25.7617, "longitude": -80.1918, "radius": 15, "distance_unit": "mile"}]
            },
            "age_min": 25,
            "age_max": 65,
            "genders": [1, 2]
        }
    }
]

# --- 3. GENERATE ADS ---
ads = [
    # AS_Prospecting_LAL_1%_Past_Leads
    {
        "id": "349509876001",
        "campaign_id": "12020987654321",
        "adset_id": "23850987654301",
        "name": "AD_LAL_Penthouse_Walkthrough_Video",
        "status": "ACTIVE",
        "creative": {
            "id": "4509876001",
            "name": "Video walkthrough of Penthouse suite",
            "title": "Tour the Ultimate Luxury Penthouse in Downtown Miami",
            "body": "Experience breathtaking skyline views, Italian marble finishes, and resort-style amenities. Schedule your private tour today.",
            "image_url": "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?w=600",
            "link_url": "https://luxurycondosmiami.com/penthouse-tour"
        }
    },
    {
        "id": "349509876002",
        "campaign_id": "12020987654321",
        "adset_id": "23850987654301",
        "name": "AD_LAL_Modern_Kitchen_Carousel",
        "status": "ACTIVE",
        "creative": {
            "id": "4509876002",
            "name": "Carousel of modern kitchen & amenities",
            "title": "Kitchens Designed for Connoisseurs",
            "body": "Wolf appliances, custom oak cabinetry, and spacious layouts designed for entertaining. Swipe to see the residences.",
            "image_url": "https://images.unsplash.com/photo-1556911220-e15b29be8c8f?w=600",
            "link_url": "https://luxurycondosmiami.com/features"
        }
    },
    # AS_Prospecting_Interest_Luxury_Real_Estate
    {
        "id": "349509876003",
        "campaign_id": "12020987654321",
        "adset_id": "23850987654302",
        "name": "AD_INT_Penthouse_Walkthrough_Video",
        "status": "ACTIVE",
        "creative": {"id": "4509876001"} # Reuses creative
    },
    {
        "id": "349509876004",
        "campaign_id": "12020987654321",
        "adset_id": "23850987654302",
        "name": "AD_INT_Floor_Plan_Static_Image",
        "status": "DISAPPROVED", # CRITICAL: Disapproved status to trigger Alert / Diagnostic
        "creative": {
            "id": "4509876003",
            "name": "Static floor plan schematic",
            "title": "Spacious 3 Bedroom / 3.5 Bathroom Floor Plans",
            "body": "Download our detailed floor plans and find the layout that fits your lifestyle. Pricing starts at $1.5M.",
            "image_url": "https://images.unsplash.com/photo-1506806732259-39c2d0268443?w=600",
            "link_url": "https://luxurycondosmiami.com/floorplans"
        },
        "ad_review_feedback": {
            "global": {
                "Housing Opportunity Violation": "Your ad violates Facebook's Advertising Policy regarding housing. Ad targeting must not discriminate against protected classes or violate housing guidelines."
            }
        }
    },
    # AS_Retargeting_Web_visitors_30d_IG_engagers_30d
    {
        "id": "349509876005",
        "campaign_id": "12020987654322",
        "adset_id": "23850987654303",
        "name": "AD_RT_Client_Testimonial_Video",
        "status": "ACTIVE",
        "creative": {
            "id": "4509876004",
            "name": "Video customer testimonial",
            "title": "Why They Chose Luxury Condos Miami",
            "body": "\"The buying process was seamless, and the views are absolutely unmatched!\" Hear from our actual buyers.",
            "image_url": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=600",
            "link_url": "https://luxurycondosmiami.com/testimonials"
        }
    },
    {
        "id": "349509876006",
        "campaign_id": "12020987654322",
        "adset_id": "23850987654303",
        "name": "AD_RT_Private_Tour_Static_Image",
        "status": "ACTIVE",
        "creative": {
            "id": "4509876005",
            "name": "Private tour request ad",
            "title": "Book Your VIP Private Tour This Weekend",
            "body": "Select units are ready for immediate viewing. Click to reserve your exclusive private showing of the property.",
            "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=600",
            "link_url": "https://luxurycondosmiami.com/tour-booking"
        }
    },
    # AS_Local_Broad_15mi_Radius
    {
        "id": "349509876007",
        "campaign_id": "12020987654323",
        "adset_id": "23850987654304",
        "name": "AD_LOCAL_Subdivision_Aerial_Drone",
        "status": "ACTIVE",
        "creative": {
            "id": "4509876006",
            "name": "Aerial drone shot of community site",
            "title": "New Construction Homes in Miami's Most Desired Area",
            "body": "Pre-construction pricing now open. Single family homes starting from the high $800k. Only 12 lots remaining.",
            "image_url": "https://images.unsplash.com/photo-1513694203232-719a280e022f?w=600",
            "link_url": "https://miamisubdivision.com/register"
        }
    },
    {
        "id": "349509876008",
        "campaign_id": "12020987654323",
        "adset_id": "23850987654304",
        "name": "AD_LOCAL_Entrance_Rendering",
        "status": "ACTIVE",
        "creative": {
            "id": "4509876007",
            "name": "3D rendering of neighborhood entrance",
            "title": "Welcome to Pinecrest Meadows",
            "body": "Gated security, tree-lined avenues, and community parks. Build your dream home today. Pre-construction register open.",
            "image_url": "https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=600",
            "link_url": "https://miamisubdivision.com/register"
        }
    }
]

# --- 4. GENERATE INSIGHTS DATA (DAILY BREAKDOWN OVER 30 DAYS) ---
# We will generate daily performance for each ad for the past 30 days.
# To make it realistic, we will inject issues that occur at specific points.

insights = []

# Base performance characteristics for ads:
# - AD_LAL_Penthouse_Walkthrough_Video (ad_id: 349509876001): Very high CTR, low CPC, high conversions, stable
# - AD_LAL_Modern_Kitchen_Carousel (ad_id: 349509876002): Average CTR, average CPA, stable
# - AD_INT_Penthouse_Walkthrough_Video (ad_id: 349509876003): Decent CTR, but higher CPC (interest targeting has higher CPM), high CPA
# - AD_INT_Floor_Plan_Static_Image (ad_id: 349509876004): Low CTR, high CPC, high CPA. Disapproved on Day 27.
# - AD_RT_Client_Testimonial_Video (ad_id: 349509876005): High CTR, high Conversion Rate, low CPA, low spend cap
# - AD_RT_Private_Tour_Static_Image (ad_id: 349509876006): Average CTR, high lead value, low CPA
# - AD_LOCAL_Subdivision_Aerial_Drone (ad_id: 349509876007): High CTR initially, but extreme ad fatigue! Frequency rises, CTR drops, CPC rises.
# - AD_LOCAL_Entrance_Rendering (ad_id: 349509876008): Low spend, average CTR.

ad_metadata = {
    "349509876001": {"campaign_id": "12020987654321", "adset_id": "23850987654301", "name": "AD_LAL_Penthouse_Walkthrough_Video", "campaign_name": "CAM_LEAD_Luxury_Condos_Prospecting", "adset_name": "AS_Prospecting_LAL_1%_Past_Leads"},
    "349509876002": {"campaign_id": "12020987654321", "adset_id": "23850987654301", "name": "AD_LAL_Modern_Kitchen_Carousel", "campaign_name": "CAM_LEAD_Luxury_Condos_Prospecting", "adset_name": "AS_Prospecting_LAL_1%_Past_Leads"},
    "349509876003": {"campaign_id": "12020987654321", "adset_id": "23850987654302", "name": "AD_INT_Penthouse_Walkthrough_Video", "campaign_name": "CAM_LEAD_Luxury_Condos_Prospecting", "adset_name": "AS_Prospecting_Interest_Luxury_Real_Estate"},
    "349509876004": {"campaign_id": "12020987654321", "adset_id": "23850987654302", "name": "AD_INT_Floor_Plan_Static_Image", "campaign_name": "CAM_LEAD_Luxury_Condos_Prospecting", "adset_name": "AS_Prospecting_Interest_Luxury_Real_Estate"},
    "349509876005": {"campaign_id": "12020987654322", "adset_id": "23850987654303", "name": "AD_RT_Client_Testimonial_Video", "campaign_name": "CAM_LEAD_Luxury_Condos_Retargeting", "adset_name": "AS_Retargeting_Web_visitors_30d_IG_engagers_30d"},
    "349509876006": {"campaign_id": "12020987654322", "adset_id": "23850987654303", "name": "AD_RT_Private_Tour_Static_Image", "campaign_name": "CAM_LEAD_Luxury_Condos_Retargeting", "adset_name": "AS_Retargeting_Web_visitors_30d_IG_engagers_30d"},
    "349509876007": {"campaign_id": "12020987654323", "adset_id": "23850987654304", "name": "AD_LOCAL_Subdivision_Aerial_Drone", "campaign_name": "CAM_AWARE_Subdivision_Launch_Local", "adset_name": "AS_Local_Broad_15mi_Radius"},
    "349509876008": {"campaign_id": "12020987654323", "adset_id": "23850987654304", "name": "AD_LOCAL_Entrance_Rendering", "campaign_name": "CAM_AWARE_Subdivision_Launch_Local", "adset_name": "AS_Local_Broad_15mi_Radius"},
}

cumulative_reach = {ad_id: 0 for ad_id in ad_metadata}

for i in range(DAYS):
    current_day = start_date + timedelta(days=i)
    date_str = current_day.strftime("%Y-%m-%d")
    
    # Simulate variations due to weekend vs weekdays (weekends generally have slightly lower conversions and higher CPMs)
    day_multiplier = 0.85 if current_day.weekday() in [5, 6] else 1.05
    
    for ad_id, meta in ad_metadata.items():
        # Handle disapproved ad
        if ad_id == "349509876004" and i >= 27:
            # Day 27 onwards, this ad is disapproved, no delivery!
            continue
            
        # Target daily budget allocation
        if ad_id == "349509876001": # Prospecting LAL Video ($120 ad set budget, 70% share)
            spend = 84.00 * day_multiplier * random.uniform(0.95, 1.05)
            cpm = 18.50 * random.uniform(0.95, 1.05)
            ctr = 2.10 * random.uniform(0.90, 1.10)
            conv_rate = 0.085 # 8.5% click-to-lead
        elif ad_id == "349509876002": # Prospecting LAL Carousel ($120 budget, 30% share)
            spend = 36.00 * day_multiplier * random.uniform(0.95, 1.05)
            cpm = 20.00 * random.uniform(0.95, 1.05)
            ctr = 1.45 * random.uniform(0.90, 1.10)
            conv_rate = 0.060 # 6% click-to-lead
        elif ad_id == "349509876003": # Prospecting Interest Video ($80 budget, 60% share)
            spend = 48.00 * day_multiplier * random.uniform(0.95, 1.05)
            cpm = 26.00 * random.uniform(0.95, 1.05) # Higher CPM due to interest overlap & competition
            ctr = 1.65 * random.uniform(0.90, 1.10)
            conv_rate = 0.045 # 4.5% click-to-lead
        elif ad_id == "349509876004": # Prospecting Interest Static ($80 budget, 40% share)
            spend = 32.00 * day_multiplier * random.uniform(0.95, 1.05)
            cpm = 24.00 * random.uniform(0.95, 1.05)
            ctr = 0.90 * random.uniform(0.90, 1.10)
            conv_rate = 0.025 # 2.5% click-to-lead (Poor performance)
        elif ad_id == "349509876005": # Retargeting Video ($50 budget, 65% share)
            spend = 32.50 * day_multiplier * random.uniform(0.95, 1.05)
            cpm = 35.00 * random.uniform(0.95, 1.05) # Retargeting CPM is higher
            ctr = 3.20 * random.uniform(0.90, 1.10)
            conv_rate = 0.12 # 12% click-to-lead
        elif ad_id == "349509876006": # Retargeting Static ($50 budget, 35% share)
            spend = 17.50 * day_multiplier * random.uniform(0.95, 1.05)
            cpm = 38.00 * random.uniform(0.95, 1.05)
            ctr = 2.40 * random.uniform(0.90, 1.10)
            conv_rate = 0.10 # 10% click-to-lead
        elif ad_id == "349509876007": # Local Awareness Drone ($100 budget, 75% share)
            spend = 75.00 * day_multiplier * random.uniform(0.95, 1.05)
            
            # SIMULATION: Ad Fatigue! Over the course of 30 days, frequency rises and performance degrades.
            # Day 0 to 10: High CTR (2.8%), Low CPM ($7.50)
            # Day 11 to 20: Medium CTR (1.8%), Med CPM ($10.00)
            # Day 21 to 30: Low CTR (0.8%), High CPM ($14.00)
            if i < 10:
                cpm = 7.50 * random.uniform(0.95, 1.05)
                ctr = 2.80 * random.uniform(0.90, 1.10)
            elif i < 20:
                cpm = 10.00 * random.uniform(0.95, 1.05)
                ctr = 1.80 * random.uniform(0.90, 1.10)
            else:
                cpm = 14.00 * random.uniform(0.95, 1.05)
                ctr = 0.85 * random.uniform(0.85, 1.15) # Performance fatigue drop!
                
            conv_rate = 0.015 # Awareness campaign, low lead rate
        elif ad_id == "349509876008": # Local Awareness Entrance ($100 budget, 25% share)
            spend = 25.00 * day_multiplier * random.uniform(0.95, 1.05)
            cpm = 8.50 * random.uniform(0.95, 1.05)
            ctr = 1.20 * random.uniform(0.90, 1.10)
            conv_rate = 0.010
            
        # Metric Calculations
        impressions = int((spend / cpm) * 1000)
        clicks = int(impressions * (ctr / 100))
        
        # Reach calculation (Cumulative overlap simulator)
        # For awareness, reach is high. For retargeting, reach is small and frequency builds.
        if ad_id in ["349509876005", "349509876006"]: # Retargeting: frequency rises fast
            reach_ratio = random.uniform(0.20, 0.35)
        elif ad_id in ["349509876007", "349509876008"]: # Awareness: frequency rises, but broad reach
            # Over time, reach increases slower as it saturates
            reach_ratio = max(0.15, 0.80 - (i * 0.02))
        else: # Prospecting LAL/Interest: healthy broad targeting
            reach_ratio = random.uniform(0.60, 0.75)
            
        new_reach = int(impressions * reach_ratio)
        cumulative_reach[ad_id] += new_reach
        reach = int(new_reach * random.uniform(0.98, 1.02))
        
        frequency = round(impressions / max(1, reach), 2)
        if frequency < 1.0:
            frequency = 1.01
            
        # Conversions (Leads or Page Views)
        # Awareness objective optimize for reach, outcomes optimize for Leads
        lead_metric = "onsite_conversion.lead_grouped"
        actions = []
        action_values = []
        
        # Standard actions (always clicks and landing page views)
        actions.append({"action_type": "link_click", "value": str(clicks)})
        actions.append({"action_type": "post_engagement", "value": str(int(clicks * random.uniform(1.2, 1.5)))})
        
        leads_count = 0
        if meta["campaign_name"] != "CAM_AWARE_Subdivision_Launch_Local":
            leads_count = int(clicks * conv_rate * random.uniform(0.90, 1.10))
            if leads_count > 0:
                actions.append({"action_type": lead_metric, "value": str(leads_count)})
                # Let's say each real estate lead has a nominal valuation of $150
                action_values.append({"action_type": lead_metric, "value": str(leads_count * 150.0)})
                # Mock Pixel lead vs Conversions API lead discrepancy data
                actions.append({"action_type": "offsite_conversion.fb_pixel_lead", "value": str(int(leads_count * 0.80))}) # Pixel captures ~80%
                actions.append({"action_type": "offsite_conversion.custom.server_lead", "value": str(leads_count)}) # CAPI captures 100%
        else:
            # Awareness actions: mostly page views, very few leads
            page_views = int(clicks * random.uniform(0.5, 0.7))
            actions.append({"action_type": "landing_page_view", "value": str(page_views)})
            leads_count = 1 if (random.random() < 0.20) else 0
            if leads_count > 0:
                actions.append({"action_type": lead_metric, "value": str(leads_count)})
                action_values.append({"action_type": lead_metric, "value": str(leads_count * 150.0)})
        
        # Format CPC and CTR
        cpc = str(round(spend / max(1, clicks), 2))
        ctr_val = str(round(ctr, 2))
        cpm_val = str(round(cpm, 2))
        
        insights.append({
            "campaign_id": meta["campaign_id"],
            "campaign_name": meta["campaign_name"],
            "adset_id": meta["adset_id"],
            "adset_name": meta["adset_name"],
            "ad_id": ad_id,
            "ad_name": meta["name"],
            "spend": str(round(spend, 2)),
            "impressions": str(impressions),
            "reach": str(reach),
            "frequency": str(frequency),
            "clicks": str(clicks),
            "cpc": cpc,
            "cpm": cpm_val,
            "ctr": ctr_val,
            "actions": actions,
            "action_values": action_values,
            "date_start": date_str,
            "date_stop": date_str
        })

# Write outputs as Meta API payload format
with open("mock_data/campaigns.json", "w") as f:
    json.dump({"data": campaigns}, f, indent=2)

with open("mock_data/adsets.json", "w") as f:
    json.dump({"data": ad_sets}, f, indent=2)

with open("mock_data/ads.json", "w") as f:
    json.dump({"data": ads}, f, indent=2)

with open("mock_data/insights.json", "w") as f:
    json.dump({"data": insights}, f, indent=2)


# --- 5. GENERATE RAW CONVERSION EVENTS (PIXEL VS CAPI DISCREPANCY LOGS) ---
# To test `/tracking-health` (pixel vs CAPI match quality, deduplication event_id errors),
# we will generate 100 lead events, each representing a user lead form submission.
# Some will have both browser & server events, some only server, some browser only,
# and some will have matching event_ids while others have duplicate counts due to missing event_ids.

events = []
base_event_time = int(datetime.now().timestamp()) - 86400 * 3 # 3 days ago

first_names = ["John", "Sarah", "Michael", "Emily", "David", "Jessica", "James", "Amanda", "Robert", "Ashley", "Daniel", "Megan"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez"]
cities = ["Miami", "Fort Lauderdale", "Coral Gables", "Key Biscayne", "Homestead", "Hialeah"]

# Generate 80 physical lead actions
for idx in range(1, 81):
    event_id = f"evt_lead_{1000 + idx}"
    event_time = base_event_time + idx * 3000 + random.randint(-500, 500)
    
    first = random.choice(first_names)
    last = random.choice(last_names)
    email = f"{first.lower()}.{last.lower()}{random.randint(10,99)}@gmail.com"
    phone = f"+1305555{random.randint(1000, 9999)}"
    city = random.choice(cities)
    ip_addr = f"172.56.21.{random.randint(1, 254)}"
    user_agent = "Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1"
    
    # Scenario definitions:
    # 1-40: Healthy Deduplicated (both browser and server with event_id)
    # 41-55: CAPI Only (server event sent, no browser event - e.g., ad blocker blocked pixel. This is healthy and expected)
    # 56-65: Pixel Only (browser event sent, no server event - e.g., server failed to fire or lag)
    # 66-75: Deduplication Issue (both browser and server sent, but EVENT_ID is missing or mismatched! This causes double counting!)
    # 76-80: Bad Match Quality (server event sent with missing user data like email or phone)
    
    scenario = "healthy"
    if 41 <= idx <= 55:
        scenario = "capi_only"
    elif 56 <= idx <= 65:
        scenario = "pixel_only"
    elif 66 <= idx <= 75:
        scenario = "dedup_fail"
    elif 76 <= idx <= 80:
        scenario = "low_match_quality"
        
    # User Data Hash Simulation (SHA256 mock)
    user_data = {
        "em": f"hashed_{email}",
        "ph": f"hashed_{phone}",
        "ge": f"hashed_{random.choice(['m', 'f'])}",
        "ct": f"hashed_{city.lower()}",
        "st": "hashed_fl",
        "country": "hashed_us",
        "client_ip_address": ip_addr,
        "client_user_agent": user_agent
    }
    
    # 1. BROWSER EVENT
    if scenario in ["healthy", "pixel_only", "dedup_fail"]:
        browser_evt = {
            "event_name": "Lead",
            "event_time": event_time,
            "event_source": "browser",
            "pixel_id": PIXEL_ID,
            "event_id": event_id if scenario != "dedup_fail" else None, # MISSING event_id causes deduplication failure!
            "user_data": {
                "client_ip_address": ip_addr,
                "client_user_agent": user_agent
                # Browser typically has cookie IDs but fewer PII details unless advanced matching is on
            }
        }
        events.append(browser_evt)
        
    # 2. SERVER EVENT (CAPI)
    if scenario in ["healthy", "capi_only", "dedup_fail", "low_match_quality"]:
        server_user_data = user_data.copy()
        if scenario == "low_match_quality":
            # Strip PII (no email, no phone) to show low match score warning
            server_user_data = {
                "client_ip_address": ip_addr,
                "client_user_agent": user_agent
            }
            
        server_evt = {
            "event_name": "Lead",
            "event_time": event_time + 2, # Server fires split-second later
            "event_source": "server",
            "pixel_id": PIXEL_ID,
            "event_id": event_id if scenario != "dedup_fail" else f"evt_lead_diff_{random.randint(9000, 9999)}", # MISMATCHED or missing event_id
            "user_data": server_user_data
        }
        events.append(server_evt)

# Save events list
with open("mock_data/conversions_api_events.json", "w") as f:
    json.dump({"events": events}, f, indent=2)

print("Mock data generated successfully in the 'mock_data' folder.")
