#Generator with batch processing
#Machine learning models frequently process data in batches.
def batch_generator(data, batch_size):

    for i in range(0, len(data), batch_size):
        yield data[i:i + batch_size]


dataset = list(range(1, 11))

for batch in batch_generator(dataset, 3):
    print(batch)