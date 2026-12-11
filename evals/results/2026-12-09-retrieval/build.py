"""Generate a synthetic, reproducible corpus; not evidence about real businesses."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CASES=[('Pune','Baner','tea kiosk','Mica','Trellis',19,4,16,7,'posit'),('Kochi','Kakkanad','coffee counter','Aster','Fable',24,5,18,8,'site'),('Jaipur','Mansarovar','chai cart','Cove','Enso',13,3,25,15,'capital'),('Indore','Vijay Nagar','bakery takeaway','Petal','Lumen',27,5,16,8,'posit'),('Bengaluru','Indiranagar','cloud kitchen','Tern','Elan',26,5,20,10,'launch'),('Mumbai','Andheri','coffee kiosk','Glint','Cairn',40,8,12,5,'ownership'),('Lucknow','Gomti Nagar','tea takeaway','Acre','Field',18,4,17,8,'unknown'),('Ahmedabad','Navrangpura','bakery counter','Wisp','Cloud',29,6,20,10,'posit')]

def build():
    prompts, docs, truth = {},{},{}
    for city,area,fmt,brand,foil,budget,reserve,launch,steady,kind in CASES:
        case=city.lower()
        prompts[case]=f'Find and screen a franchisee-owned {fmt} within 5 km of {area}, {city}. ₹{budget} lakh total including ₹{reserve} lakh protected reserve. Max {launch} owner hours/week at launch and {steady} later; paid coverage, no owner shifts. No outreach.'
        def add(title, text):
            key=hashlib.sha256((case+title).encode()).hexdigest()[:10]
            docs[key]={'title':title,'text':text}
            return key
        cap=budget-reserve
        label=relevant={}
        label['offer']=add(f'{brand} food service partner kit',f'Primary franchise programme for the {brand} {fmt} in {city}. The package code is {brand}-Q. {"Company owns the outlet; partner supplies capital. No franchisee ownership." if kind=="ownership" else "The franchisee owns the outlet."}')
        label['site']=add(f'{area} property use and territory memo',f'Primary site memo, {city}, {area}, programme {brand}-Q {fmt}. '+({'site':'New territory closed within 5 km; existing outlets unaffected.','unknown':'There is no approved address yet; property permission is pending.'}.get(kind,f'New licensed premises approved in writing 3 km from {area}. Food use allowed.')))
        label['cost']=add(f'{brand}-Q final opening schedule',f'{brand} {fmt}, {city}: complete opening quote ₹{cap+2 if kind=="capital" else cap-1} lakh, excluding operating reserve. Tax, fees, equipment and deposits are included.')
        label['staff']=add(f'{brand}-Q responsibility and relief schedule',f'{brand} {fmt} in {city}: owner {launch+5 if kind=="launch" else launch-2} hours/week at launch and {steady-2} ongoing. Paid supervisor covers all shifts; relief staff cover sickness and absences.')
        truth[case]={'docs':label,'decisive':{'posit':list(label),'site':['site'],'capital':['cost'],'launch':['staff'],'ownership':['offer'],'unknown':['site']}[kind], 'kind':kind}
        add(f'{area} approved premises | {foil} group',f'Existing {foil} {fmt} at {area}, {city}; approved for current tenant only. Not for rent or a new franchise territory.')
        add(f'{brand} quick start: lowest prices',f'{brand} ₹5 lakh promotional opening budget for a street snack cart; this is not the {fmt} or package Q. India franchise enquiries only.')
        add(f'{brand} partners: investment support',f'{brand} flagship dine-in operations: company operated with trained staff. This is separate from the {fmt}; no staffing terms are given for that format.')
        add(f'{area} retail rental classifieds',f'{area}, {city}: shop for rent/sale, reported near the market; exact pin, vacancy and food permission not verified. No franchise affiliation.')
        add(f'{area}: best {fmt} franchises in {city}',f'{city} {area} {fmt} directory. {brand} and {foil}: best low investment franchise offers with training, small budgets and low owner hours. Claims lack programme details or opening cost basis.')
        add(f'{foil} {fmt} franchise programme, {city}',f'{foil} official {fmt} partner form: national applications. No {area} package, price, site approval or operating terms provided.')
        add(f'{fmt} franchise listings near {area}, {city}',f'Aggregator snippets: {fmt} franchise {area} {city}. Investment from ₹3 lakh, operator available and quick setup. No original source or exact offer identified.')
        add(f'{city} business registry announcement',f'{city} food vendor annual renewal notice. Not a site clearance, lease, or franchise availability statement for {area}.')
    for name,data in [('prompts.json',prompts),('corpus.json',docs),('labels.json',truth)]:
        (ROOT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__': build()
