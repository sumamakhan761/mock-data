import os
import json
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 5000
DATA_DIR = os.path.dirname(os.path.abspath(__file__))

class MetaAPISimulator(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Clean logging
        print(f"[Meta API Simulator] {self.address_string()} - - {format%args}")

    def send_json_response(self, status_code, data):
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode('utf-8'))

    def load_json_file(self, filename):
        filepath = os.path.join(DATA_DIR, filename)
        if not os.path.exists(filepath):
            return None
        with open(filepath, 'r') as f:
            return json.load(f)

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        query_params = urllib.parse.parse_qs(parsed_url.query)
        
        # Meta API endpoints are usually prefixed with a version, e.g., /v18.0/
        clean_path = path.replace('/v18.0/', '/').replace('/v19.0/', '/')
        
        # 1. GET CAMPAIGNS
        if clean_path.endswith('/campaigns'):
            data = self.load_json_file('campaigns.json')
            if data:
                return self.send_json_response(200, data)
            return self.send_json_response(404, {"error": "Campaigns file not found"})

        # 2. GET ADSETS
        elif clean_path.endswith('/adsets'):
            data = self.load_json_file('adsets.json')
            if data:
                return self.send_json_response(200, data)
            return self.send_json_response(404, {"error": "Adsets file not found"})

        # 3. GET ADS
        elif clean_path.endswith('/ads'):
            data = self.load_json_file('ads.json')
            if data:
                return self.send_json_response(200, data)
            return self.send_json_response(404, {"error": "Ads file not found"})

        # 4. GET INSIGHTS
        elif clean_path.endswith('/insights'):
            data = self.load_json_file('insights.json')
            if not data:
                return self.send_json_response(404, {"error": "Insights file not found"})
            
            # Simple query filtering (e.g. by date range or level)
            insights_list = data.get("data", [])
            
            # Filter by date range if provided in query params
            start_date = query_params.get('time_range', [None])[0]
            if start_date:
                # Meta API uses format: time_range={'since':'YYYY-MM-DD','until':'YYYY-MM-DD'}
                try:
                    # Parse time_range query string
                    tr_dict = json.loads(start_date)
                    since = tr_dict.get('since')
                    until = tr_dict.get('until')
                    if since and until:
                        insights_list = [
                            ins for ins in insights_list 
                            if since <= ins["date_start"] <= until
                        ]
                except Exception:
                    pass
            
            # Filter by specific level (campaign, adset, ad) if requested
            level = query_params.get('level', [None])[0]
            # (In a real mock server, we would aggregate data if level='campaign', 
            # but returning the granular data is usually sufficient for testing)
            
            return self.send_json_response(200, {"data": insights_list})

        # 5. GET AD COMMENTS
        # Match pattern: /<ad_id>/comments
        elif '/comments' in clean_path:
            # Extract ad_id from path
            parts = clean_path.strip('/').split('/')
            if len(parts) >= 2 and parts[1] == 'comments':
                ad_id = parts[0]
                comments_data = self.load_json_file('ad_comments.json')
                if comments_data:
                    # Filter comments by ad_id
                    for item in comments_data.get("data", []):
                        if item.get("ad_id") == ad_id:
                            return self.send_json_response(200, {"data": item.get("comments", [])})
                    # Return empty array if ad has no comments
                    return self.send_json_response(200, {"data": []})
            
            # Fallback if no specific ad ID or format mismatch
            all_comments = self.load_json_file('ad_comments.json')
            return self.send_json_response(200, all_comments or {"data": []})

        # 6. GET PRODUCT CATALOG PRODUCTS
        elif 'catalog' in clean_path or 'products' in clean_path:
            data = self.load_json_file('catalog.json')
            if data:
                return self.send_json_response(200, data)
            return self.send_json_response(404, {"error": "Catalog file not found"})

        # 7. GET LANDING PAGES STATUS
        elif 'landing-pages' in clean_path or 'landing_pages' in clean_path:
            data = self.load_json_file('landing_pages.json')
            if data:
                return self.send_json_response(200, data)
            return self.send_json_response(404, {"error": "Landing pages file not found"})

        # 8. GET CONVERSIONS EVENT LOG
        elif 'conversions' in clean_path or 'events' in clean_path:
            data = self.load_json_file('conversions_api_events.json')
            if data:
                return self.send_json_response(200, data)
            return self.send_json_response(404, {"error": "Conversions file not found"})

        # 9. HEALTH CHECK / ROOT
        elif clean_path == '/' or clean_path == '/health':
            return self.send_json_response(200, {
                "status": "healthy",
                "message": "Meta Ads Mock API Simulator is running!",
                "endpoints": [
                    "/v18.0/act_<AD_ACCOUNT_ID>/campaigns",
                    "/v18.0/act_<AD_ACCOUNT_ID>/adsets",
                    "/v18.0/act_<AD_ACCOUNT_ID>/ads",
                    "/v18.0/act_<AD_ACCOUNT_ID>/insights",
                    "/v18.0/<AD_ID>/comments",
                    "/v18.0/catalog/products",
                    "/landing-pages",
                    "/conversions"
                ]
            })

        else:
            return self.send_json_response(404, {"error": f"Endpoint {path} not simulated in mock server."})

def run():
    print(f"Starting Meta API Mock Server on port {PORT}...")
    print(f"Base API URL will be: http://localhost:{PORT}/v18.0")
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, MetaAPISimulator)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.server_close()

if __name__ == '__main__':
    run()
