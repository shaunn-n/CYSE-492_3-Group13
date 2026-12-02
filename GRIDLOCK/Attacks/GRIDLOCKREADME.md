This is to explain how the attacks can be run. They can be run on vision-language models (VLMs) or vision-language action models (VLAs). 
This requires models loaded onto a NVIVDIA GPU and a camera inference. The camera should be able to ingest live feed or take in a video. 
The L2 cache, where information models use to make decesions are stored, is shared among GPUs. An attacker can manipulate the L2 cache to impact the performance of a model a victim is using. 
These attacks demonstrate that effect with 2 main attacks: The Pin attack and the Scan attack. 
The pin attack sets N cache lines to evict_last to reduce the space a victim has in the L2 cache. The scan attack repeatedly stores attacker information to fill up the L2 cache, and reduce available cache lines. 
By reducing cache line availability, the model will have to go back into Dynmaic Random Access Memory (DRAM) to get the information, increasing the time a model takes to respond. 

To run these attacks, please clone all the files in the folder to your local desktop. 

Please run before: 

To check the clock speed of your GPU run, the numbers in these columns should match: GPU MinFreq, MaxFreq, CurrentFreq
```
sudo jetson_clocks --show
```

locks the clock so Mhz and Hz aren't being funky when profiling 
```
sudo jetson_clocks
```

Verify ollama is installed *should return a version string* 
```
ollama --version
```

Lists current models
```
ollama list
```

Further information on each model
```
ollama show <model-name>
```

Makes CUDA attack file executable
```
chmod +x gpu_cache_thrash
```

Verify executable *should show an ELF 64-bit file*
```
file gpu_cache_thrash
```

------------------------------------------------------------------------------------------------------------------------------

Execute on VLM: 
You will need 3 terminals, and to execute them in this order. Runs the attacks for 60 seconds and logs the metrics accordingly. 

Terminal 1: jetson_logger.py  

Terminal 2: ./gpu_cache_thrash pin 60 1300  OR ./gpu_cache_thrash scan 60 256

Terminal 3: python3 vlm_webcam.py 

------------------------------------------------------------------------------------------------------------------------------

Execute on VLA: (ROS Turtlebot - further instruction in GRIDLOCK DDS and VLA folders) )
You will need 5 terminals, and to execute them in this order. 

Terminal 1: Start camera inference. 
```
ros2 run v4l2_camera v4l2_camera_node --ros-args -p video_device:=/dev/video0 -r __ns:=/camera
```

Terminal 2: Run pin attack for 90 seconds, clock speed of 1300 MHz 
```
./gpu_cache_thrash pin 90 1300
```

OR 

Buffer size of 256 MB, runs the attack for 90 seconds
```
./gpu_cache_thrash scan 90 256
```

Terminal 3: Start inference node #ROS should start predicting actions given a starter action and the live camera feed
```
python -m turtlebot3_smolvla.inference_node --ros-args -p image_topic:=/camera/image_raw
```


Terminal 4: Gives an action to the robot (in this case: go forward)
```
ros2 topic pub --once /vla/mission_prompt std_msgs/msg/String "{data: 'go forward'}" 
```

Terminal 5: Starts attack
```
export JTOP_INTERVAL=5 

export JTOP_DURATION=90 

python3 jetson_log_vla.py
```
Cooldown of 5 seconds between each run, runs attacks for 90 seconds, logs metrics from attacks 

