#AI application: Processing multiple predictions
predictions = [0.85, 0.45, 0.92, 0.30]

for prediction in predictions:

    if prediction >= 0.5:
        print("Positive prediction")

    else:
        print("Negative prediction")