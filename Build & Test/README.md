Reference the Requirements Specification & Detailed Design document for the test cases & requirements.

## Project status/results
The project is currently in a state where the design work has been completed, but due to delays in the magnet order, structural components dependent on the magnet/magnetic field were unable to be built/tested. The magnet array structure is largely incomplete, except for one milled ring. The OCRA1 board has been tested & validated. The Gradient Amplifier and T/R Switch are ready for immediate testing. The RF Amplifier requires more power components, matching capacitors, and a safety plan. The RF coil has been wound with its board soldered, the gradient coil is awaiting construction. The control software is complete, while the image reconstruction software pipeline is complete except for an npz -> h5 file conversion. With incomplete work across subsystems, much system integration work & testing remains. All the planned designs are documented.

**Met Requirements**:
* FUN-3, FUN-4, FUN-5
* COM-2
* ENV-1
* REL-1
* POW-1, POW-3
* ME-1
* I/O-2
* CON-1
* COST-1
* SCH-1, SCH-2

**Remaining Work**:
* System Integration
* FUN-1, FUN-2, FUN-6
* PER-1, PER-2, PER-3
* COM-1
* POW-2
* ME-2
* I/O-1, I/O-3
* TEST-1

## Test results and analysis
**Completed Test Cases**: 02, 06, 07, 08

### Test 02: Gradient System Functionality
Pending heatsink plan for full testing and biasing. Biasing depends on supply current, so final plan needs to be made for power supplies before too much time is spent tuning. Batteries are perfectly linear but bulky and needs recharging. Switching power supplies have noise that could affect the ultra-precise signal, but can handle high currents indefinitely. Amplifier has lots of filtering so it should be a non issue. Short circuit test and initial biasing experiments done.

### Test 06: Frame
To test the tolerance of the milling capabilities a scaled down version of the ring was created first to meet the .05mm tolerance. We needed to meet this tolerance, so the sleeves would fit snugly, and the pockets were milled in the correct position. The test ring was successful; this allowed us to confidently mill an entire ring knowing it will be milled to the correct tolerances. After the full ring was milled, we press fit the polycarbonate sleeves into the pockets. The sleeves fitting first try was a result of the successful testing done earlier. 

### Test 07: Control Unit
The referenced sequence files can be found in the Appendices/sdrlab/osii_marcos_tse/seq directory.

![grad_xyz test](../images/grad_xyz_bench_test.png)

Above is the result of a gradient test on SDRLab & OCRA1, across the x, y, and z channels. This pulse was generated with the bench_tse_1tr_grad_only.seq file, matching the expected output precisely in amplitude and timing. This test illustrates the correct functionality of the OCRA1 board, and also the software pipeline using MaRCoS to command the SDRLab.

![rf_pulse test](../images/rf_pulse.png)

![larmor_freq test](../images/larmor_freq.png)

Above is the result of a RF Larmor frequency excitation pulse test on the SDRLab. The oscilloscope was connected to the TX0 output of the SDRLab, set to capture when the bench_rf_pulses.seq file was run. The pulses were spaced exactly 10ms apart as defined in the sequence file, and when zoomed into a pulse, the frequency measurement was at 2.083MHz---a 0.81% difference from the 2.1MHz requirement. This test demonstrates the software pipeline's ability to correctly command RF transmissions from the SDRLab, and the SDRLab's ability to generate a pulse at the required Larmor frequency.

### Test 08: Image Reconstruction
Using open-source test data, we ran through the image reconstruction code and confirmed we can pass ISMRMRD data through MRPro and produce an image and perform post-processing actions such as filtering.  We were unable to confirm receiving and using Rx data from the MRI. 

## Key Accomplishments
* Sharply reduced the cost for a minimum-working low-field MRI. Our estimated full system cost is around $6,700, whereas OSII's system costs $22,000.
  * 69.55% reduction in system cost, of an already affordable low-field MRI system.
* Design innovations upon the OSII design: ring redesign, MaRCpS control console + custom software
* One MDF ring milled with the custom design, with polycarbonate holds printed & fitted.
* Software pipeline: Working control system with SDRLab, image reconstruction code pipeline complete
* Fully constructed electronics boards: OCRA1, GA2, T/R Switch, RF Amplifier, Gradient Filter.
* Magnets delivered 12/08/2026.
