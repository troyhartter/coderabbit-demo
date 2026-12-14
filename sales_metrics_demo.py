# Sales Pipeline Calculator

def quota_attainment(closed_revenue, annual_quota):
    return (closed_revenue / annual_quota) * 100

def average_deal_size(closed_revenue, deals_won):
    return closed_revenue / deals_won

def pipeline_coverage(open_pipeline, remaining_quota):
    return open_pipeline / remaining_quota

def weighted_pipeline(deal_value, win_probability):
    return deal_value * win_probability

# Example sales metrics
annual_quota = 1500000
closed_revenue = 400000
open_pipeline = 3000000
deals_won = 4

print("Quota attainment:", quota_attainment(closed_revenue, annual_quota))
print("Average deal size:", average_deal_size(closed_revenue, deals_won))
print("Pipeline coverage:", pipeline_coverage(open_pipeline, annual_quota - closed_revenue))
print("Weighted pipeline:", weighted_pipeline(100000, 25))
