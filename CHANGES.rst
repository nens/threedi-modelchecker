Changelog of threedi-modelchecker
=================================

2.18.28 (unreleased)
--------------------

- Add warning check 1407 and error check 1408 for the number of DEM pixels in the
  largest computational cell (minimum_cell_size * 2^(nr_grid_levels - 1)).
  Thresholds are 5e5 and 2e6 pixels.


2.18.27 (2026-11-09)
--------------------

- Fix check for nonexistent tags so that it can handle invalid integer strings (nens/rana#5291)


2.18.26 (2026-10-15)
--------------------

- Fix geometry export where Pump.type is involved (nens/threedi-modelchecker#530)
- Fix SurfaceNodeInflowAreaCheck so that it takes the SurfaceMap's percentage into account (nens/rana#4847)
- Fix the exchange level check that was erroneously giving errors when a DEM was present (nens/rana#5186)
- The checks of the presence of water balance settings are now INFO, because user may
  not be interested in using the water balance tool at all (nens/rana#4976).


2.18.25 (2026-07-29)
--------------------

- Fix check 71 where operator precendence caused incorrect behaviour


2.18.24 (2026-07-27)
--------------------

- Fix incorrect query in check W253 that caused errors for valid pumps (nens/threedi-modelchecker#531)


2.18.23 (2026-07-14)
--------------------

- Add check (W4001) that warns when orifice discharge coefficient are NULL (default discharge coefficient will be used) (nens/rana#4590)


2.18.22 (2026-07-09)
--------------------

- Removed minimum length check for orifices (W203) (nens/rana#4548)
- Reclassified checks 0045, 0046, 0047, 0071, 0091, 0253 (two checks), 0329 and 0800 from FUTURE_ERROR to ERROR (nens/rana#4522)


2.18.21 (2026-06-25)
--------------------

- Limit standalone pumps (E0254) to only connection nodes with exchange type connected


2.18.20 (2026-06-11)
--------------------

- Add check (E0254) for standalone pumps connected to isolated notes that are not embedded (nens/rana#4282)
- Fix check (W0901) for obstacles without any effects (nens/rana#4271)


2.18.19 (2026-05-05)
--------------------

- Add check (W4001) that warns when discharge_capacity is set on broad-crested orifices (nens/rana#4143)
- Add check (W0615) that warns when the total percentage mapped to the same surface via SurfaceMap is greater than 100% (nens/rana#3863)
- Add check (E1028 and E1209) for matching time units for boundary conditions (nens/rana#3619)
- Add check (W0220) that warns when the sum of the weights in MeasureMap for a single control are not 1+/-0.01 (nens/rana#3597)
- Add check (W0058) that warns when a closed culvert or pipe is embedded (nens/threedi-modelchecker#408)
- Fix bugs that could cause checks W0053, I0057, W0058 and W0098 to crash (nens/rana#3933)-


2.18.18 (2026-04-10)
--------------------

- Drop numpy 1 support
- Drop Python 3.9 support and add Python 3.14 to test matrix
- Bump threedi-schema to 0.301
- Improve description for check 616 (nens/threedi-modelchecker#507)
- Narrow check 617 to only warn when dry_weather_flow and surface is empty (nens/threedi-modelchecker#507)


2.18.17 (2026-02-12)
--------------------

- Fix github workflow.


2.18.16 (2026-02-12)
--------------------

- Ignore ValueError in TagsValidCheck. (#512)
- Add check 0801 to warn if obstacle does not affect any type of water flow. (#510)


2.18.15 (2025-11-11)
--------------------

- Broaden check 0107. (#494)
- Add check 0075 to give a warning when a 2D boundary condition partially overlaps a grid refinement area. (#356)
- Allow smaller convergence_eps value (#511)


2.18.14 (2025-09-01)
--------------------

- Fix small error in check 0045. (#495)
- Run check 0252 on isolated and connected pipes, and on storage area NULL and 0. (#492)
- Change minimum friction_coefficient value for check 314. (#491)
- Only raise error 0307 when dem file is specified. (#490)
- Add check 624 to warn if surface and dry weather flow have no map. (#489)
- Fix geometry return for check 201 (#504)
- Clarify message for check 0106 (#502)


2.18.13 (2025-07-25)
--------------------

- Convert value fields of type enum, returned by export_with_geom, to proper string representation


2.18.12 (2025-07-21)
--------------------

- Clarify message for warning 616 (#487)


2.18.11 (2025-07-16)
--------------------

- Convert value fields, returned by export_with_geom, containing WKB to WKT


2.18.10 (2025-07-15)
--------------------

- Add warning for settings tables that contain data but related use settings is not True (#485)


2.18.9 (2025-06-30)
-------------------

- Add check for unique pump_map.pump_id (#483)


2.18.8 (2025-06-24)
-------------------

- Add a bunch of missing not null checks


2.18.7 (2025-06-17)
-------------------

- Add not null check for surface_map.percentage and dry_weather_flow_map.percentage (#480)


2.18.6 (2025-06-12)
-------------------

- Add not null check for cross_section_shape in CrossSectionLocation, Culvert, Orifice, Pipe, and Weir


2.18.5 (2025-06-02)
-------------------

- Add geom object to result of ChannelManholeLevelCheck (#472)


2.18.4 (2025-05-23)
-------------------

- Prevent geometry exporter from failing or causing downstream failues when geometry in error row is not a WKBElement
- Fix `geom` returned with the ConnectionNodesDistance check


2.18.3 (2025-05-08)
-------------------

- Remove not null check for memory_control.action_value_2 (#468)


2.18.2 (2025-05-01)
-------------------

- Exclude embedded nodes from check for connection node storage area (check 45)


2.18.1 (2025-04-28)
-------------------

- Fix checks 1604 and 1605 from stalling execution
- Fix checks that fail on empty cross_section_table
- Add checks for NULL grid_level for grid_refinement_area and grid_refinement_line
- Fix check 0329 to only raise when none of the associated tables contain data
- Add check 1207 for time_units in boundary_condition_1d, boundary_condition_2d, lateral_1d and lateral_2d


2.18.0 (2025-04-16)
-------------------

- Add exporter that includes geometries


2.17.14 (2025-04-03)
--------------------

- Remove warning level override for old enum checks.


2.17.13 (2025-03-18)
--------------------

- Set minimum threedi-schema version instead of hard pin.


2.17.12 (2025-03-18)
--------------------

- Bump threedi-schema to 0.300.19


2.17.11 (2025-03-12)
--------------------

- Bump threedi-schema to 0.300.18


2.17.10 (2025-03-11)
--------------------

- Fix cross section checks to not break with undefined shape
- Bump threedi-schema to 0.300.17


2.17.9 (2025-03-06)
-------------------

- Bump threedi-schema


2.17.8 (2025-03-05)
-------------------

- Bump threedi-schema


2.17.7 (2025-02-27)
-------------------

- Bump threedi-schema


2.17.6 (2025-02-27)
-------------------

- Store epsg name and code in context instead of session


2.17.5 (2025-02-18)
-------------------

- Fix tests to be compatible with threedi-schema 0.300.9


2.17.4 (2025-02-18)
-------------------

- Check with error_code=71 has become FUTURE_ERROR
- Check with error_code=91 has become FUTURE_ERROR
- Check with error_code=253 has become FUTURE_ERROR
- Check with error_code=329 has become FUTURE_ERROR


2.17.3 (2025-02-05)
-------------------

- Check with error_code=46 has become FUTURE_ERROR
- Check with error_code=800 has become FUTURE_ERROR
- Removed checks: 28, 186, 1601, 1602, 1603. Can be re-added at a later stage.
- Checks with error_code in [95, 96, 97] are not only run for channels.
- Some textual fixes.


2.17.2 (2025-01-31)
-------------------

- Fix in session.epsg_ref_code


2.17.1 (2025-01-31)
-------------------

- Fix typos in session.epsg_ref_name and session.epsg_ref_code
- Ensure that id's created via factory models, used for testing, always autoincrement


2.17.0 (2025-01-24)
-------------------

- Bump schema version to 0.300
- Fix incorrect name of Tags table


2.16.1 (2025-01-23)
-------------------

- Adapt to match some name changes in threedi-schema


2.16.0 (2025-01-16)
-------------------

- Adapt to schema 230 where all geometries use the model CRS and model_settings.epsg_code is no longer available
- Remove checks for model_settings.epsg_code (317 and 318)
- Remove usage of epsg 4326 in the tests because this CRS is no longer valid
- Remove no longer needed transformations
- Add checks for mathing epsg in all geometries and raster files
- Add checks for valid epsg (existing code, projected, in meters) which requires pyproj
- Change ConnectionNodeCheck (201) to require minimum distance of 10cm


2.15.0 (2025-01-08)
-------------------

- Change minimum python version to 3.9 in pyproject.toml, update test matrix.
- Check if tables related to use_* settings in model_settings and simulation_template settings are populated
- Warn if tables related to use_* settings in model_settings and simulation_template settings are populated while use_* settings is false
- Add test for check descriptions.
- Collect all foreign key checks and give them a uniform error or warning (0001)
- Add unique check for boundary_condition_1d.connection_node_id
- Add checks for dry_weather_flow_distribution.distribution format, length and sum
- Add check if geometries for orifice, weir and pipe match their connection nodes
- Add check if geometries for control_measure_map, dry_weather_flow_map, surface_map and pump_map match the object they connect
- Add check if windshielding geometry matches with that of the linked channel
- Add check if the geometry of boundary_condition_1d, control_measure_location, lateral_1d, and pump matches with that of the linked connection node
- Add check if the geometry of memory_control or table_control matches to that of the linked object


2.14.1 (2024-11-25)
-------------------

- Fix descriptions of several checks


2.14.0 (2024-11-25)
-------------------

- Modify existing checks to work with schema changes for 1D


2.13.0 (2024-10-14)
-------------------

- Add GDAL 3.6 test to workflow matrix.
- Modify tests for schema 0.227
- Add test to ensure that only one type of measure_variable is associated to a single control


2.12.0 (2024-09-10)
-------------------

- Modify existing checks to work with schema changes for 2d and 1d2d
- Add checks to test if `ExchangeLine.channel_id` and `PotentialBreach.channel_id` refer to existing channels
- Add checks for new tag columns


2.11.0 (2024-09-09)
-------------------

- Adapt modelchecker to work with schema upgrades for boundary conditions and laterals (0.225)


2.10.3 (2024-09-05)
-------------------

- Add checks for tags in tables ControlMemory, ControlTable, ControlMeasureLocation and ControlMeasureMap


2.10.2 (2024-09-02)
-------------------

- Rename groundwater.equilibrium_infiltration_rate_type to equilibrium_infiltration_rate_aggregation
- Rename control_measure_location.object_id to connection_node_id


2.10.1 (2024-08-20)
-------------------

- Add check for control_table.action_table contents


2.10.0 (2024-08-16)
-------------------

- Adapt modelchecker to work with schema upgrades for structure control (0.224)


2.9.0 (2024-08-01)
------------------

- Adapt modelchecker to work with schema upgrades for inflow (0.223)


2.8.1 (2024-07-24)
------------------

- Add explicit support for NumPy 2.
- Require rasterio>=1.3.10.


2.8.0 (2024-05-22)
------------------

- Adapt modelchecker to work with schema upgrades for model settings (0.222)


2.7.3 (2024-05-22)
------------------

- Expand description of check 188.
- Add missing spaces in error message for check 185.


2.7.2 (2024-04-23)
------------------

- Fix bug with check 183


2.7.1 (2024-04-22)
------------------

- Add info check 1406 to inform the user if a raster is not compressed.
- Add check 799 to warn if raster friction pixels are < 1 while Chezy friction is selected
- Change error message for check 1500
- Fix check 183 which failed in the QGIS plugin


2.7.0 (2024-03-12)
------------------

- Support geopackage
- Support changes in threedi-schema (0.220) needed for geopackage support


2.6.2 (2024-02-29)
------------------

- Add warning check (0616) for surfaces for which no inflow is generated because of the surface table not being referred to in global settings.
- Add warning check (0617) to warn if the surface table referred to in global settings is empty and no inflow will be generated for it.
- Remove warning check 0029.


2.6.1 (2024-02-20)
------------------

- Add warning check (1500) to warn about a friction value <= 1 for Chezy friction
- Add warning check (1501) to warn about friction values <= 1 or Chezy friction


2.6.0 (2024-01-31)
------------------

- Add error check (0020) for CrossSectionLocation.friction_value because that check is no longer included in the factory checks.
- Add error check (0080) for absent CrossSectionLocation.friction_value and CrossSectionDefinition.friction_values for TABULATED_YZ shape
- Add error check (0087) for correct formatting of space separated list of values for variable friction
- Add error check (0180) for variable friction and variable vegetation parameters only be used together with TABULATED_YZ shape
- Add error check (0181) for correct number of values for variable friction and variable vegetation parameters
- Add warning check (0182) for fixed and variable vegetation parameters in combination with non-conveyance friction
- Add warning check (0183) for fixed and variable vegetation parameters in combination with conveyance friction
- Add warning check (0184) for fixed and variable friction in combination with non-conveyance friction
- Add warning check (0185) for fixed and variable friction in combination with conveyance friction
- Add error check (0186) for using variable friction or vegetation with open, monotonically increasing z profile
- Add error check (0187) for correct formatting of space separated list of variable vegetation parameters
- Add error check (0188) for all friction values non-negative and smaller than 1 for Manning friction
- Add error check (0189) for all friction values non-negative for Chezy friction
- Add error check (0190) for non-negative fixed vegetation parameters
- Add error check (0191) for non-negative variable vegetation parameters
- Add error check (0192) for disallowing fixed vegetation with Manning friction
- Add error check (0193) for disallowing variable vegetation with Manning friction
- Add error check (0194) for requiring that either all or none fixed vegetation parameters are defined
- Add error check (0195) for requiring that either all or none variable vegetation parameters are defined



2.5.2 (2024-01-19)
------------------

- Order exported schematisation checks rst table to prevent unnecessarily large git diffs in threedi-docs.
  To facilitate this, sets of strings in error messages have been converted to lists of strings.


2.5.1 (2023-12-19)
------------------

- Use Type instead of type so the library works on Python 3.8.


2.5.0 (2023-12-18)
------------------

- Add warning check 208 to check if a(n) (impervious) surface's geometrical area
  differs by more than 1 m2 from its defined area

- Add info check 57 to check if pipes and culverts have closed cross-sections.

- Fix check 325; it was giving a warning whenever an interception_file was used.

- Add info check 802 for grid refinement levels equal to kmax.

- Add warning check 615 to check if a surface map references an invalid surface.

- Add error check 1405 to make sure that a DEM does not have more than 5e9 pixels.


2.4.0 (2023-09-19)
------------------

- Unmark checks 26, 27, 28 and 29 as beta.


2.3.0 (2023-08-14)
------------------

- Support marking checks as beta, so they will only be executed with allow_beta_features=True

- Add beta check 26 to make sure friction types with conveyance are only used on v2_cross_section_location

- Add beta check 27 to make sure friction types with conveyance are only used on tabulated rectangle,
  tabulated trapezium, or tabulated yz shapes.

- Add beta check 28 to make sure cross-sections with conveyance friction monotonically increase in width

- Add beta check 29 to advise users to use friction with conveyance on cross-sections where it is possible,
  but they haven't done so.

- Ignore TypeError raised on check 797 when grid_space is null.


2.2.4 (2023-06-15)
------------------

- Fixed check 204; it now only applies to broad crested weirs/orifices.


2.2.3 (2023-06-14)
------------------

- Ignore tiny floating-point deviations in RasterGridSizeCheck (check 798).

- Add check 327 to make sure vegetation drag is only used if the friction type is Chezy.

- Change log level of check 63 from ERROR to WARNING


2.2.2 (2023-05-17)
------------------

- Rewrite release workflow to use a supported github action for github release.

- Build the release with the build package instead of setuptools.


2.2.1 (2023-05-16)
------------------

- Fixed incorrect units in pumpstation check 66.


2.2.0 (2023-05-15)
------------------

- Added check 98: cross-section diameters must not be smaller than 0.1 m.

- Changed check 324 to 1151, to keep the aggregation settings checks grouped together.

- Clarified error message for check 206 and Use0DFlowCheck.

- Added --ignore-checks option on the modelchecker check command to ignore all checks matching a regex pattern.

- Added check 614 to make sure that no more than 50 surfaces are linked to a connection node.

- Added check 1152 to ensure all aggregation setting timesteps are the same.

- Added check 1153 to ensure all aggregation setting timesteps are less than the global settings timestep.

- Added check 1154 to ensure aggregation settings are present with all the aggregation_method-flow_variable pairs listed in the docs.

- Added checks 45 and 360 to ensure that channel, pipe and culvert dist_calc_points and global_settings dist_calc_points, respectively, are at least 5 metres.


2.1.1 (2023-05-08)
------------------

- Vegetation_drag column names have changed. Update column names in code.

- Bump threedi-schema version to 0.217.0.

- Raster checks 10001-10004 have been renamed to 1401-1404 to stay within 4 digits.

- Added check 1227: if v2_control.control_id references an id, the table it references must contain that id.

- Added check 56: the cross-sections on a channel must either all be open or all be closed.

- Added check 63: pumpstation capacity and storage at the end node must be set so the water level doesn't rise more than 1 m/s.

- Added check 613: the combined surface area linked to a connection node must not be more than 10000 m2.

- Added check 8: all of the ids in the database must be a positive signed 32-bit integer.


2.1.0 (2023-03-27)
------------------

- Add support for designating beta features in threedi-schema. If a user puts a
  non-null value in a column marked as beta in threedi-schema, a BetaFeaturesCheck
  error 1300 will be raised by the modelchecker. The allow-beta flag has been added
  to the CLI interface to disable this check temporarily.

- Add errors and warnings for vegetation_drag input. Both rasters and global values.

- Added check 73: groundwater boundaries are allowed only when there is
  groundwater hydraulic conductivity.

- Added check 74: groundwater boundary types are not allowed on 1D boundary
  conditions.

- Added groundwater 1D2D range checks for manholes, channels, and pipes for
  exchange_thickness, hydraulic_conductivity_in, and hydraulic_conductivity_out.


2.0.1 (2023-03-20)
------------------

- Pin minor version for threedi-schema dependency.


2.0.0 (2023-03-20)
------------------

- Add warning 108: the crest_level of a weir or orifice cannot be lower than
  the bottom_level of any manhole it is connected to.

- Add info 109 and 110: the bottom level of a manhole cannot be higher than
  the reference level of the closest cross-section of any channel it is
  connected to. threedigrid-builder automatically fixes this, hence info
  instead of warning.
- Rewrite command-line client. The ``--sqlite`` argument is now an argument of the
  ``check`` command, not of the main ``threedi_modelchecker`` group. To run a check,
  the new syntax is

  ``threedi_modelchecker check -s <your database>.sqlite -l <desired check level>``

- Add new command, ``export-checks``. This exports all checks executed by the model
  checker as an RsT table or in CSV format, as specified by the optional ``--format``
  argument. The check output can also be dumped to a file using ``--file``.

- Compatibility fix with rasterio 1.3.6.

- Drop SQLAlchemy 1.3 support, add 2.0 support.

- Add check 326: this gives an info message if a record exists in the simple_infiltration
  table, but is not referenced from the global settings.

- Add check 66: this raises a warning if a pumpstation empties its storage area in less than one timestep.

- Add check 1205 to make sure that a timeseries is not an empty string.

- Add checks 1206 to confirm that the timesteps in all boundary condition timesteps are the same.


1.0.1 (2023-02-02)
------------------

- Fixed warning 94; warn if height is not empty (instead of width).

- Fixed bug in check 81.


1.0.0 (2023-01-19)
------------------

- Separate the schema to a separate package: threedi-schema.

- Removed threedi_modelchecker.schema, threedi_database, threedi_model,
  ThreediDatabase. Import these from threedi-schema.

- Remove simulation templates generation code.


0.35.2 (2023-01-18)
-------------------

- Optimize check 275 (potential breach interdistance)

- Snap v2_calculation_point to their channel geometry (with a tolerance of 1E-7
  degrees) in migration 213 (v2_connected_pnt -> v2_potential_breach).

- Added range checks on exchange_line and potential_breach (265, 276, 277).

- Added check that a boundary condition timeseries starts at timestamp 0 (1204).

- Add checks for completely empty rasters (extended raster range checks 781-796).


0.35.1 (2023-01-11)
-------------------

- Fixed error messages 274 and 275.


0.35 (2023-01-10)
-----------------

- Schema version 214: remove v2_connected_pnt, v2_calculation_point,
  and v2_levee. The 'displaced' 1D2D points (mostly, breaches) are copied
  to v2_potential_breach, which also contains information about breaches.
  The levees are copied to v2_obstacle (which resets their primary key).
  Schema versions 211, 212 and 213 prepared for this change.

- Added error 274; a potential breach cannot be closer than 1m to the channel
  ending. It can be exactly on it (to allow breaches from connection nodes).

- Added error 275; a potential breach cannot be closer than 1m to another one.
  It can be exactly on another one (to allow 2 breach options on 1 node).

- Adapt warning 263: only emit a warning when an exchange line length is < 80%
  of the corresponding channel length.


0.34 (2022-12-12)
-----------------

- Added TABULATED_YZ (7) and INVERTED_EGG (8) cross section definition types.

- Added warning 94 for CIRCLE, EGG and INVERTED EGG crossections having a height.

- Added errors 95, 96 and 97 for invalid YZ profiles.


0.33 (2022-12-06)
-----------------

- Added v2_potential_breach and v2_exchange_line (schema version 211).

- Added RasterIO as an optional raster interface.

- The ThreediModelChecker context now accepts a "context_type" and "raster_interface"
  fields.

- Python 3.7 support is dropped.


0.32 (2022-11-16)
-----------------

- Added raster checks: file validity, has one band, has crs, range check.
  For DEM only it is also checked if pixels are square and crs is projected.

- Added warning 325: interception_file given and interception_global not.

- Adapted errors 404, 405, 407, 410, 412, 414, 416, 419 to emit a warning when a
  raster is given but its corresponding global value is not. This global value
  will be used as a fallback value on pixels where the supplied raster has no data.

- Added error 421: v2_groundwater.groundwater_hydro_connectivity >= 0.

- New schema version (210): added v2_simple_infiltration.max_infiltration_capacity
  and corresponding checks 422 (>= 0) and 423 (warning when it is NULL and there is a file).

- Added error 424: v2_interflow.hydraulic_conductivity >= 0.

- Added error 425: v2_groundwater.initial_infiltration_rate >= 0.

- Added error 426: v2_groundwater.equilibrium_infiltration_rate >= 0.

- Added error 427: v2_groundwater.infiltration_decay_period > 0.

- Added warning 428 when v2_groundwater.groundwater_hydro_connectivity is NULL and
  a groundwater_hydro_connectivity_file is supplied.

- Migration to schema version 210 also fixes errors 421, 424, 425, 426, 427 by
  replacing negative values with NULL.

- All settings checks are now done only on the first global settings entry.

- Added "AllEqual" warnings (codes 330 and further) that check whether grid builder global
  settings are all the same in case there are multiple records.

- Added a unique check on v2_manhole.connection_node_id.


0.31 (2022-11-02)
-----------------

- Added error 324: warning when v2_aggregation_settings.flow_variable and
  .aggregation_method are not unique together.

- Added a check (207) for absence on index on connection_node geometry.

- Removed the side-effect of check 201 that enables spatial indexes.

- Added a check (254) for bottom_level presence for nodes without connected objects.

- Added ModelSchema.set_spatial_indexes and corresponding cli command.


0.30 (2022-10-24)
-----------------

- Emit an error for 0-width cross section definition. Before, only warnings were
  emitted.

- Changed flooding_threshold (numerical settings) maximum from 0.3 to 0.05.

- Removed PostGIS support.

- Removed v2_surface_map.surface_type.

- Check that refinement_level is not greater than kmax (E0800).

- Require at least python 3.7, sqlalchemy 1.3 and alembic 1.8 to fix a bug in migration 173.


0.28 (2022-09-20)
-----------------

- Updated schema to version 208: altered table settings (v2_global_settings):
  'maximum_table_step_size' was added and 'table_step_size_volume_2d'
  was removed.


0.27.1 (2022-05-31)
-------------------

- Fixed release script.


0.27.0 (2022-05-31)
-------------------

- Added ModelSchema().upgrade_spatialite_version (and the same argument to .upgrade) to
  upgrade the spatialite version from 3 to 4/5.

- Run unittests on spatialite 3 and 4.

- Improved performance of upgrading an empty database.

- Remove all NOT NULL, unique, and foreign key constraints in the spatialite.

- Fixed upgrade with backup=True on Windows.

- Added continuous integration on MacOS and Windows.


0.26.1 (2022-04-11)
-------------------

- The simulation template worker does not add default for maximum_time_step anymore.
  This wasn't necessary (the checker ensures that the setting is there when using
  time step stretch) and it lead to errors if the maximum_time_step was set to a value
  lower than sim_time_step when not using time step stretch.


0.26.0 (2022-03-17)
-------------------

- Automatically (re)create views in the spatialite after performing a schema upgrade.


0.25.4 (2022-03-10)
-------------------

- Fixed bug in timeseries checks 1201 and 1202.

- Prevent usage of GeoAlchemy 0.11 (because of a known issue).


0.25.3 (2022-02-07)
-------------------

- Add warning: cross section (tabulated) should start with 0.

- Pass temporary database copy file in a different context so it is opened
  one time, previously it was opened twice which results in errors on Windows.


0.25.2 (2022-01-26)
-------------------

- Re-enable Python 3.6 compatibility.


0.25.1 (2022-01-26)
-------------------

- Fix package.


0.25.0 (2022-01-26)
-------------------

- Updated DWF calculation to match ThreediToolBox update.

- Included Surface in DWF calculation.


0.24.2 (2022-01-18)
-------------------

- Bugfix: DWF lateral upload wrong api call.

- Allow isolated manholes that are not connected to anything (emit warning instead
  of error).

- Added threedi_modelchecker.__version__.

- Added automatic release to PyPI.

- Use the threedi-api-client beta release instead of checking out from github.


0.24.1 (2022-01-17)
-------------------

- Bugfix: DWF lateral upload fails due to incorrect function arguments.


0.24 (2022-01-17)
-----------------

- Bugfix: Need to convert lateral geometry from str to dict representation.

- Add dem_obstacle_detection != True check.

- Added check on water_level_ini_type.

- Interpret empty strings the same as NULL in initial (groundwater) level file
  fields (simulation template worker).

- Set interpolate flag for boundary conditions from extractor default to True.

- Added dry weather flow calculation.


0.23 (2022-01-11)
-----------------

- Added security measures on connection for untrusted sqlite input.

- Added ThreediDatabase.check_integrity().

- Disabled temporary patch: require initial groundwaterlevel files to be present.


0.22 (2022-01-10)
-----------------

- Added legacy migrations down to version 160.


0.21 (2022-01-04)
-----------------

- Reduced level of bank level check to warning.

- Reduced level of v2_connection_nodes.the_geom_linestring to info.

- Minor typographic fixes.


0.20.2 (2021-12-28)
-------------------

- Convert v2_global settings enum values before using them in openapi models.

- Added checks for channel and culvert geometry distance to connection nodes.

- Added checks for illegal combinations of use_2d_flow, use_1d_flow, manhole_storage_area
  and dem file presence.

- Changed cross section location geometry check to WARNING.

- This release requires at least geoalchemy2 0.9.0.

- Changed some nullability and geometry validity checks to WARNING.

- Removed check 0101 (bank level not NULL check).

- Only warn on dist_calc_points <= 0 and MANNING friction_value >= 1.

- Make the cross_section_location.bank_level >= reference_level check a WARNING. It will
  be corrected anyway in make_tables.


0.20.1 (2021-12-17)
-------------------

- Temporary patch: do not error if initial groundwaterlevel file is not present.

- Bugfix: Structure controls upload in simulation template generation.


0.20 (2021-12-16)
-----------------

- Bugfix: Correct parsing of discharge_coefficients in table control.

- Removed timed control parsing, there are no models using it.

- Set maximum_time_step to sim_time_step if maximum_time_step is NULL or
  less than sim_time_step. Reverts change in 0.19.


0.19 (2021-12-15)
-----------------

- Set maximum_time_step to NULL where timestep_plus is not used.

- Replaced the generic timeseries check to more specific ones. The timeseries are
  not required anymore to be of the same length. Added checks are: timesteps should be
  >= 0 and increasing.


0.18 (2021-11-25)
-----------------

- Make cross section definition checks more informative.

- Display the table name instead of the internal model name in the error
  description.

- Accept schematisations with version 173 by re-implementing the last migration from
  the old stack.

- Updated settings checks to match the current API.


0.17 (2021-11-03)
-----------------

- Added `id` (boundary sqlite id)  and `type` (1D or 2D)  field to generated boundaries JSON file.


0.16 (2021-11-02)
-----------------

- Added support for saving 1D initial waterlevel (from file), 2D initial waterlevel and initial groundwaterlevel in API.
  Note: uses first initial waterlevel (aggregation) resource found for 1D, 2D or groundwater.

0.15 (2021-10-25)
-----------------

- Simulation templates can be saved (asynchroniously) to the API

- Added support for extracting simulation template information from
  an sqlite file. This information includes: settings, boundary conditions,
  laterals, structure controls and initial waterlevels.

- Added log levels (INFO, WARNING, ERROR). The level of the checker can be
  adjusted through ThreediModelChecker().errors and .checks. The command-line
  interface also supports the --level parameter.

- Fixed formatting of the command-line interface output.

- Removed the summarize (--sum, --no-sum) option from the command-line interface.

- Complete run through of the checks.

- Added an error codes to each check.

- Added an initial migration (0200) that adds the tables only when necessary. In
  this way, empty and existing sqlite files can be initialized.

- Added a migration (0201) that replaces friction_type=4 with 2.

- Added a migration (0202) that removes all v1 tables and views.

- Added a migration (0203) that drops v2_connection_nodes.the_geom_linestring and
  v2_aggregation_settings.aggregation_in_space.

- Fixed compatibility with SQLAlchemy 1.4.*.


0.14 (2021-07-29)
-----------------

- Added FileExistsCheck.


0.13 (2021-06-17)
-----------------

- Fixed Pumpstation.lower_stop_level check.


0.12 (2021-04-19)
-----------------

- Added ThreediDatabase.session_scope context manager.

- Set WARNING in description of check on storage area of an isolated manhole.

- Added database schema revision management using alembic. The ModelSchema has
  two new methods: .get_version() and .upgrade().


0.11 (2021-01-26)
-----------------

- Add check `ConnectionNodesDistance` which ensure all connection_nodes have a minimum
  distance between each other.
- Set the geometry of the following tables as required: impervious_surface, obstacle,
  cross_section_location, connection_nodes, grid_refinement, surface,
  2d_boundary_conditions and 2d_lateral.
- Add check for open cross-section when NumericalSettings.use_of_nested_newton is
  turned off.
- Add checks to ensure some of the fields in numericalSettings are larger than 0.
- Add check to ensure an isolated pipe always has a storage area.
- Add check to see if a connection_node is connected to an artifact
  (pipe/channel/culvert/weir/pumpstation/orifice).


0.10.2 (2020-09-15)
-------------------

- Changed Pipe.calculation_type to include broad- and shortcrest.

- Bugfix: Pumpstation.lower_stop_level should be higher than
  models.Manhole.bottom_level.


0.10.1 (2020-05-18)
-------------------

- Bugfix: made the `ConnectionNodesLength` backwards compatible with sqlalchemy 1.1.


0.10 (2020-05-06)
-----------------

- Added `ConnectionNodesLength` check to check the length between a start- and end node
  is above a certain threshold. Configured this check for pipes, weirs and orifices.

- Configured checks to see if the length of a linestring geometry is larger than 0.05m
  for culverts and channels.

- Chaned GlobalSettings.start_date and GlobalSetting.start_time into type Text and
  added two checks to see if the fields are valid datetime and date respectively.

- Configured extra check: use_1d_flow must be set to True when your model has 1d
  elements.

- Removed `ConditionalCheck` and replaced it with `QueryCheck`.

- Added type-hinting.

- Created `CustomEnum` for `Enum` objects.


0.9 (2019-11-27)
----------------

- Fixed some misconfigured checks, see https://github.com/nens/threedi-modelchecker/issues/10.


0.8 (2019-11-26)
----------------

- Set language of travis to python and test for python 3.6 and 3.7.

- Update to following columns to be non-nullable: Levee.the_geom,
  Culvert.invert_level_start_point and Culvert.invert_level_end_point.

- Removed threedigrid from requirements.

- Configured extra checks: Pumpstation.lower_stop_level > Manhole.bottom_level.

- Configured extra checks: Pipe.invert_level >= .Manhole.bottom_level.

- Added additional check type: QueryCheck.


0.7 (2019-07-18)
----------------

- Fix setup.py.


0.6 (2019-07-18)
----------------

- Added missing NotNullChecks to the config.py


0.5 (2019-07-12)
----------------

- Retry release (release of 0.4 is missing changes).


0.4 (2019-07-12)
----------------

- Update to readme.
- No longer raise a MigrationTooHighError when the migration is larger than expected.


0.3 (2019-07-08)
----------------

- Fixed TypeError with CrossSectionShapeCheck when width/height are `None`.
- Updated some constraints on CrossSectionShapeCheck:
  - Heights of tabulated shape must be increasing.
  - Egg only requires a width, which must be greater than 0.
- Added 0 to a valid value for ZoomCategories. Also renamed the ZoomCategories names
  to something clear names.


0.2 (2019-06-12)
----------------

- Renamed some methods of ThreediModelChecker.
- Added basic to the 3di model schema: checks if the model has the latest migration
  applied and raises an error if not.
- Rewrote CrossSectionShape check to no longer use regex and added it to config.


0.1 (2019-06-04)
----------------

- Initial project structure.
- Added ORM for a threedi-model in sqlalchemy.
- Added several types of checks.
- Manually configured many checks.
- Added check factories, which generate many checks based on the ORM.
