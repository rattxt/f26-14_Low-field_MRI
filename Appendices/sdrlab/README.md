# f26-14_Bench-Top_Low-field_MRI

## MaRCoS Environment setup
The MaRCoS Wiki has many tutorials for setup, though some are outdated/unclear. Below are instructions on how to replicate the team's working setup:
### Tutorial 1 (https://github.com/vnegnev/marcos_extras/wiki/tut_set_up_marcos_software)
Follow the tutorial, but a good-known setup for PC is:
* Ubuntu 22.04 WSL
* Python 3.10.12
* NumPy 1.21.5
* msgpack 1.0.3
* GCC 11.4.0
* CMake 3.27.9
* Verilator 4.106

Also switch the branches for the following repos:
* marcos_client: 35b9066 (origin/master) or origin/mimo
* marcos_server: 9dc1a81
* marga:         5bddc13 (origin/master)

### Essential libraries in `marcos_pack`
* marcos_client
* marcos_server
* marcos_extras
* marga
* marga_pulseq

## Running sequences
**SDRLab + PC Hardware Setup**
* SDRLab connected to 5V power supply, ethernet -> PC
* PC should run code on wsl, with a terminal sshed into the SDRLab (`ssh root@`)
  * in the root dir of the SDRLab, run `./start_marcos.sh`, which installs the MaRCoS FPGA image and starts the MaRCoS server.
  * `Ctrl + C` to stop running the MaRCoS server on the SDRLab.
  * `poweroff` to safely shutdown the SDRLab. Wait until the red LED stops blinking to unplug power.

The osii_marcos_tse code package is custom written software by the F26-14 MDE Team, to run [pre-written OSII One 3D TSE mapping sequences](https://zenodo.org/records/21807140) in our MaRCoS + RedPitaya SDRLab 122-16 build. It is meant to be run on the PC. The pre-written .seq files OSII used were written for the Nexus Console, a more advanced and expensive console system.

The code package can be used to translate Nexus-console .seq files, simulate expected outputs of sequences, and run bench tests on system hardware.

The code package contains software to setup on the SDRLab itself as well, but 