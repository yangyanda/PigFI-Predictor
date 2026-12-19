"""Generate fictional feeder visits and demonstrate construction of the 53 predictors.
This is an example for already ordered, non-overlapping visits with complete histories.
It does not implement the original farm-specific screening or weather linkage.
"""
from pathlib import Path
from datetime import datetime, timedelta
import csv
import json
import math
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parent


def build():
    for k in range(3):
        # Each iteration begins a new fictional animal's history.
        previous = []
        for j in range(18):
            start = datetime(2024, 7, 5 + k, 4, 0) + timedelta(minutes=95*j + j % 4)
            duration = round(0.8 + ((3*j + 7*k) % 19) * 0.35, 2)
            bw = round(48 + 23*k + j*0.05, 2)
            temp = round(24 + 3*math.sin(j/5), 2)
            rh = 62 + (j + k) % 14
            current = dict(start=start, end=start+timedelta(minutes=duration),
                           duration=duration, bw=bw, intake=round(duration*(30+5*k)+j%5))
            # Use only completed earlier visits. Current intake is the optional label.
            h = [v for v in previous if v['end'] < start]
            if len(h) >= 10:
                day = [v for v in h if v['start'].date() == start.date()]
                a = [v['intake'] for v in h]
                b = [v['duration'] for v in h]
                hour = start.hour
                angle = 2*math.pi*hour/24
                count = int(duration >= 5)
                x = dict(hour=hour, minute=start.minute, weekday=start.weekday(), month=start.month,
                         sin_hour=math.sin(angle), cos_hour=math.cos(angle),
                         is_daytime=int(6 <= hour < 18), is_night=int(not 6 <= hour < 18),
                         time_block=['night','morning','afternoon','evening'][hour//6],
                         event_rank_in_day=len(day)+1, feeding_time=duration,
                         prev_feed_intake_g=a[-1], prev_feeding_time=b[-1],
                         interval_since_last_event_min=(start-h[-1]['end']).total_seconds()/60,
                         cum_feed_today_before_event=sum(v['intake'] for v in day),
                         cum_feeding_time_today_before_event=sum(v['duration'] for v in day),
                         cum_event_count_today_before_event=len(day),
                         pig_mean_intake=mean(a), pig_sd_intake=stdev(a),
                         pig_mean_feeding_time=mean(b), pig_sd_feeding_time=stdev(b),
                         pig_cv_intake=stdev(a)/mean(a), pig_cv_feeding_time=stdev(b)/mean(b),
                         weight=bw, weight_is_zero=0, metabolic_weight=bw**0.75,
                         prev_intake_per_kg=a[-1]/bw, prev_intake_per_metabolic=a[-1]/bw**0.75,
                         pig_mean_intake_per_kg_hist=mean(h[i-1]['intake']/h[i]['bw'] for i in range(1,len(h))),
                         pig_mean_intake_per_metabolic_hist=mean(h[i-1]['intake']/h[i]['bw']**0.75 for i in range(1,len(h))),
                         equipment=f'demo_feeder_{k}', pen=f'demo_pen_{k}', farm='demo_farm',
                         province='demo_region', unit='demo_unit', dispensing_count=count,
                         portion_weight=500, dispense_load=500*count, temperature=temp, humidity=rh,
                         thi=0.8*temp+(rh/100)*(temp-14.4)+46.4, temperature_sq=temp**2,
                         humidity_sq=rh**2, temp_x_humidity=temp*rh)
                for w in (3,5,10):
                    x[f'mean_intake_last{w}'] = mean(a[-w:])
                    x[f'std_intake_last{w}'] = stdev(a[-w:])
                    x[f'mean_feeding_time_last{w}'] = mean(b[-w:])
                x['feed_intake_g'] = current['intake']
                yield x
            previous.append(current)


if __name__ == '__main__':
    fields = json.loads((ROOT/'model_info.json').read_text(encoding='utf-8'))['features']
    with (ROOT/'synthetic_features.csv').open('w', encoding='utf-8', newline='') as out:
        writer = csv.DictWriter(out,fieldnames=fields+['feed_intake_g'])
        writer.writeheader()
        writer.writerows(build())
