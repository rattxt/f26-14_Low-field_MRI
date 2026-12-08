Reference the Requirements Specification & Detailed Design document for the test cases & requirements.

## Project status/results
The project is currently in a state where _________.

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
**Completed Test Cases**: 02, 06, 07

**Test 02**: TODO

**Test 06**: TODO

**Test 07**:
The references sequence files can be found in the Appendices/sdrlab/osii_marcos_tse/seq directory.
![grad_xyz test](../images/grad_xyz_bench_test.png)
Above is the result of a gradient test on SDRLab & OCRA1, across the x, y, and z channels. This pulse was generated with the bench_tse_1tr_grad_only.seq file, matching the expected output precisely in amplitude and timing. This test illustrates the correct functionality of the OCRA1 board, and also the software pipeline using MaRCoS to command the SDRLab.

![rf_pulse test](../images/rf_pulse_bench_test.png)
![larmor_freq test](../images/larmor_freq.png)
Above is the result of a RF Larmor frequency excitation pulse test on the SDRLab. The oscilloscope was connected to the TX0 output of the SDRLab, set to capture when the bench_rf_pulses.seq file was run. The pulses were spaced exactly 10ms apart as defined in the sequence file, and when zoomed into a pulse, the frequency measurement was at 2.083MHz---a 0.81% difference from the 2.1MHz requirement. This test demonstrates the software pipeline's ability to correctly command RF transmissions from the SDRLab, and the SDRLab's ability to generate a pulse at the required Larmor frequency.

## Key Accomplishments
* Sharply reduced the cost for a minimum-working low-field MRI. Our system costs around $6,300, whereas OSII's system costs $22,000.
* Design innovations upon the OSII design
* Software pipeline: Working control system, image reconstruction
* Working electronics boards: OCRA1, ______.
* One ring milled, x number of PC holds printed
* Magnets delivered.