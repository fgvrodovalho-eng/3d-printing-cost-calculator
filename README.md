# 3D Printing Cost Calculator

Estimate the price of a single print from slicer mass, print time and shop costs. The interactive Python app includes waste, energy, machine time and packaging or labor.

```sh
python -m pip install -r requirements.txt
streamlit run app.py
```

| Default example | BRL |
| --- | ---: |
| 50 g plus 10% waste at R$80/kg | 4.40 |
| 2 h at 100 W and R$1/kWh | 0.20 |
| 2 machine hours at R$1/h | 2.00 |
| Extras | 0.80 |
| Total | 7.40 |
| Price for 25% gross margin | 9.87 |

Price = cost / (1 − margin). Enter **additional** waste only if it is absent from the slicer mass. Enter machine depreciation or maintenance in the hourly rate and electricity separately.

The original Portuguese CLI is also available: `python estimar.py --help`. It applies a markup to cost. The web app expresses gross margin as a percentage of the selling price.
