This is to explain how the attacks can be run. They can be run on vision-language models (VLMs) or vision-language action models (VLAs). 
This requires models loaded onto a NVIVDIA GPU and a camera inference. The camera should be able to ingest live feed or take in a video. 
The L2 cache, where information models use to make decesions are stored, is shared among GPUs. An attacker can manipulate the L2 cache to impact the performance of a model a victim is using. 
These attacks demonstrate that effect with 2 main attacks: The Pin attack and the Scan attack. 
The pin attack sets N cache lines to evict_last to reduce the space a victim has in the L2 cache. The scan attack repeatedly stores attacker information to fill up the L2 cache, and reduce available cache lines. 
By reducing cache line availability, the model will have to go back into Dynmaic Random Access Memory (DRAM) to get the information, increasing the time a model takes to respond. 

To run these attacks, please clone all the files in the folder to your local desktop. 
