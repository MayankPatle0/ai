from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

model = DiscreteBayesianNetwork([
    ('Cloudy', 'Rain'),
    ('Rain', 'WetGrass')
])

cpd_cloudy = TabularCPD(
    variable='Cloudy',
    variable_card=2,
    values=[[0.5], [0.5]]
)

cpd_rain = TabularCPD(
    variable='Rain',
    variable_card=2,
    values=[[0.8, 0.2],
            [0.2, 0.8]],
    evidence=['Cloudy'],
    evidence_card=[2]
)

cpd_wetgrass = TabularCPD(
    variable='WetGrass',
    variable_card=2,
    values=[[0.9, 0.2],
            [0.1, 0.8]],
    evidence=['Rain'],
    evidence_card=[2]
)

model.add_cpds(cpd_cloudy, cpd_rain, cpd_wetgrass)

print("Model valid:", model.check_model())

inference = VariableElimination(model)

result = inference.query(variables=['Rain'], evidence={'WetGrass': 1})

print("\nProbability of Rain given WetGrass = True:")
print(result)