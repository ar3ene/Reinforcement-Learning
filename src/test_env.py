import gymnasium
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s %(message)s', force=True)

env = gymnasium.make ('MountainCar-v0')

for key in vars (env. spec) :
    logging.info('%s: %s', key, vars (env. spec) [key])

for key in vars (env. unwrapped):
    logging.info('%s: %s', key, vars (env. unwrapped) [key])


