'''
# UNIT 1: DEEP LEARNING FOUNDATIONS

# Install: pip install tensorflow numpy
import numpy as np
import tensorflow as tf
tf.keras.utils.set_random_seed(42)

# 1. Activation functions
x = tf.constant([-2., -1., 0., 1., 2.])
print("ReLU:", tf.keras.activations.relu(x).numpy())
print("Sigmoid:", tf.keras.activations.sigmoid(x).numpy())
print("Tanh:", tf.keras.activations.tanh(x).numpy())

# 2. Artificial neuron: z = sum(x*w) + b
x = tf.constant([2., 3.]); w = tf.constant([0.5, -0.2]); b = tf.constant(0.1)
z = tf.reduce_sum(x*w) + b
print("Weighted sum:", z.numpy(), "ReLU:", tf.nn.relu(z).numpy())

# 3. MLP / feedforward network
model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(8, activation="relu"),
    tf.keras.layers.Dense(4, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid")
])
model.summary()
    tf.constant([[0.,1.,0.]]), tf.constant([[0.1,0.8,0.1]])).numpy())
print("Sparse CCE:", tf.keras.losses.SparseCategoricalCrossentropy()(
    tf.constant([1]), tf.constant([[0.1,0.8,0.1]])).numpy())

# 5. Backpropagation: calculate gradients
xb = tf.constant([[1.,2.],[2.,1.]])
yb = tf.constant([[1.],[0.]])
with tf.GradientTape() as tape:
    pred = model(xb, training=True)
    loss = tf.reduce_mean(tf.keras.losses.binary_crossentropy(yb, pred))
grads = tape.gradient(loss, model.trainable_variables)
print("Loss:", float(loss.numpy()), "Gradient shapes:", [g.shape for g in grads])

# 6. Manual gradient descent update
weight = tf.Variable(0.50)
weight.assign_sub(0.10 * 0.30)
print("Updated weight:", weight.numpy())  # 0.47

# 7. Optimizers
optimizers = [tf.keras.optimizers.SGD(0.01),
              tf.keras.optimizers.SGD(0.01, momentum=0.9),
              tf.keras.optimizers.Adam(0.001),
              tf.keras.optimizers.RMSprop(0.001)]
print([type(o).__name__ for o in optimizers])

# 8. Initialization: He for ReLU; Glorot/Xavier often for tanh/sigmoid
init_model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(8, activation="relu", kernel_initializer="he_normal"),
    tf.keras.layers.Dense(4, activation="tanh", kernel_initializer="glorot_uniform"),
    tf.keras.layers.Dense(1, activation="sigmoid")
])

# 9. Standardization: calculate mean/std on training set only
train = np.array([[20.,100.],[40.,200.],[60.,300.]], dtype=np.float32)
test = np.array([[30.,150.]], dtype=np.float32)
mean, std = train.mean(axis=0), train.std(axis=0)
train_scaled = (train-mean)/(std+1e-7)
test_scaled = (test-mean)/(std+1e-7)
print("Scaled test:", test_scaled)

# 10. Batch normalization
bn_model = tf.keras.Sequential([
    tf.keras.Input(shape=(10,)),
    tf.keras.layers.Dense(32, use_bias=False),
    tf.keras.layers.BatchNormalization(),
    tf.keras.layers.Activation("relu"),
    tf.keras.layers.Dense(1, activation="sigmoid")
])

# 11. Dropout + L2
regularized = tf.keras.Sequential([
    tf.keras.Input(shape=(20,)),
    tf.keras.layers.Dense(64, activation="relu",
        kernel_regularizer=tf.keras.regularizers.L2(0.001)),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(1, activation="sigmoid")
])

# 12. Early stopping – pass callback to model.fit()
early_stop = tf.keras.callbacks.EarlyStopping(
    monitor="val_loss", patience=5, restore_best_weights=True)

# 13. Compile/train template
model.compile(optimizer=tf.keras.optimizers.Adam(0.001),
              loss="binary_crossentropy", metrics=["accuracy"])
# model.fit(x_train, y_train, validation_split=0.2,
#           epochs=50, batch_size=32, callbacks=[early_stop])

'''