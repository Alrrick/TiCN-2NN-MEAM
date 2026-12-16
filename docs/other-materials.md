# Use the methods with another material

The steps for building a crystal, running a simulation and measuring its
response apply to many materials. The potential files here describe Ti–C–N.

Start with the [plot tutorial](getting-started.md). Copy one case into a
new folder under `runs/` and keep changes there for comparison with the
original files.

## 1. Choose a suitable potential

An **interatomic potential** is the mathematical model for how atoms interact.
Choose one tested for the target elements, crystal structure, and research question.
Changing element names in `TiCN.meam` does not make it suitable for a new material.

For a MEAM model, check both the element library and the settings for
interactions between elements. Record the source and version of each file.
Developing a new potential also requires fitting data and independent
tests. The repository contains the fitted parameters but omits the
original fitting program.

Check these settings together when changing the model.

| Setting or file | What must match |
| --- | --- |
| `pair_style` | The kind of interaction model |
| `pair_coeff` | Potential filenames, element order, and atom-type mapping |
| `mass` | The mass assigned to each atom type |
| `atom_style` and the `.data` file | The format of the atom records |

The Ti–C–N inputs use 1 = Ti, 2 = C, 3 = N. Check the mapping for the new material.

## 2. Build the starting crystal

Choose the crystal structure, cell dimensions, and mixture of elements.
Check the atom count and composition before running the simulation.
For a random mixture, save the program and random seed used to place the atoms.
That lets someone else create the same starting structure.

Test more than one box size. If a larger box changes the result substantially,
increase the size again. This is a **convergence check**. It tests whether
the result changes by less than the study’s chosen tolerance.

The archived bulk analysis assumes 512 cubic cells. Only use
`a = (V/512)**(1/3)` when that geometry applies. For another number of cubic
cells, tell the program how many cells lie along each axis. For example,
a box with 10 cells along each axis has 1,000 cells. In the [bulk command](python-package.md),
replace `--cells 8 8 8` with `--cells 10 10 10` for that box. For a noncubic crystal, measure the
separate box directions instead of using one cube root.

## 3. Let the system settle before measuring

Set the temperature, pressure, time step, and run length for the new material.
Plot temperature, pressure, and energy over time. Choose a measurement window
after the initial changes have settled. This period is the **production stage**.

The original analysis uses early sections of the log. For a new run,
choose the block and row range based on the behaviour of that system.
Record the selection with the results.

Readings close together in time can be related. To estimate uncertainty,
compare averages over longer blocks or run independent simulations.
The spread of individual readings alone cannot establish the uncertainty
of the mean.

For formation energy, calculate references for the new material's elements with
the same potential. The Ti, C, and N reference values in the workbook do not apply
to other elements.

## 4. Check stiffness with small deformations

Use the elastic example in the [run guide](reproduction.md). Change the matching
`init_v*.mod` and `potential.mod` files for the new structure and potential.

Try several small stretches and shears. Tighten the relaxation settings and
check that the elastic constants stay close to the same values. The constants
form a table called the **elastic tensor**, which describes the response in
different directions.

The scripts report cubic averages and use `B = (C11 + 2*C12)/3`. Other
crystal symmetries may require different formulas. To check mechanical
stability, verify that the structure resists small changes in shape.
Table 6 reports static calculations. For stiffness at a nonzero
temperature, use a method that includes thermal motion.

## 5. Build and test the surface

Choose the crystal face and the elements exposed at the top and bottom.
Build a slab with enough crystal layers and enough vacuum to separate it from
its repeated copies. Test larger thicknesses, areas, and vacuum gaps to check
that the result is stable.

Check whether the two faces are equivalent and whether the slab has the intended
element ratio. Unequal or polar faces may need extra reference-energy choices.
Match the bulk reference to the slab and document the calculation of surface energy.
Control pressure only in directions where changing the box makes physical sense.
Shrinking the vacuum gap can bring neighbouring slabs into contact.

For layer rippling, export atom types and positions along the direction
perpendicular to the surface. Record the layer definitions and simulation
times. The script groups type 1 as Ti and types 2 and 3 as X. It rejects
other type numbers. Adjust these rules for other materials or for separate
carbon and nitrogen measurements.

Check layer counts, file ranges and reference distances. If atoms cross a
periodic boundary, put their positions in a consistent coordinate frame
before averaging. The [run guide](reproduction.md) explains why the original
error estimate depends on the coordinate origin. For a new study, estimate
uncertainty from independent runs or suitable blocks of time.

## 6. Leave a record others can follow

Save the exact structures, seeds, potential files, software
versions, commands, logs, and analysis ranges used for each result. Include
scripts that produce the final plots and tables.

If trajectories are too large for Git, put them in a data archive and link
to them. A checksum such as SHA-256 helps readers verify that a download
matches the original file. Test the instructions in a fresh copy of the
repository to catch missing steps.

[All guides](README.md) · [Repository guide](../README.md)
