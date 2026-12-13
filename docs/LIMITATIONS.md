# Limitations

CARDIO-AI is an educational demonstration. It is not a clinically validated device.

## Measured limits of this model

- Test accuracy is 0.7333 and recall is 0.6999. About 30 percent of the records labelled 1 were missed (1,528 false negatives) and 1,217 records labelled 0 were predicted as 1.
- All six model families ended within about 0.02 of each other, so the limit comes mostly from the data (only 11 simple inputs), not from the choice of model.
- The Random Forest fits the training rows more closely than the validation rows (accuracy 0.8239 against 0.7329).

## Data limits

- How the records were collected, and from which population, is not known. Results may not hold for other people.
- The labels come from the dataset. Their quality is not known.
- The file has impossible values (for example blood pressure 16,020). 1,385 records were removed with fixed limits. The limits are a judgement and other limits would give another data set.
- 24 duplicate rows (ignoring id) were kept.
- Gender is a code (1 or 2) without documentation. Showing 1 as Female is an assumption.
- There is no patient identifier, so a patient-level split was not possible.

## Interpretation limits

- The model score is a score for the dataset label. It is not a calibrated medical probability, and the output is not a diagnosis or a personal risk estimate.
- Permutation importance describes the model. It does not prove that an input causes disease. A pattern in the raw data (for example the lower share of label 1 among smokers) can come from the way the data was collected.
- The "what if" charts show how the model reacts when one input changes. They do not show a medical effect.

## Use limits

The app must not be used to diagnose disease, rule out disease, decide treatment, or replace assessment by a qualified healthcare professional.
