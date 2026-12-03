# Data provenance

Provided by Topic 3: last Monday 40 chicken rice portions sold out at 11:45 and more customers asked for the dish; exact unmet demand is unknown. Next Monday has a school event. Shared ingredient capacity is 65 portions. Four customers who preordered rice may switch to noodles.

Simulation assumptions: all other historical sales and sold-out statuses; weights 0.5, 0.3, 0.2; alpha 0.15 for the early rice sell-out; event beta 0.2 per dish; generated preorder IDs and one portion per customer. These four preorder records represent the known potentially switching customers, not necessarily all preorders. All are pending. Blank values mean unknown or not applicable. Historical demand should be interpreted as total demand, including preorders under the agreed model assumption; do not add them twice. Event and capacity are runtime inputs, not historical sales fields.
