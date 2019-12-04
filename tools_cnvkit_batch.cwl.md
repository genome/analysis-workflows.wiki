
Documentation for cnvkit_batch.cwl
==================================


**This page is auto-generated. Do not edit.**
# Docker Requirement


etal/cnvkit:0.9.5
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|tumor_bam|||File||
|normal_bam|||File?||
|bait_intervals|||File?||
|reference|||['null', 'string', 'File']|['.fai', '^.dict']|
|access|||File?||
|method|||string?||
|diagram|||boolean?||
|scatter_plot|||boolean?||
|drop_low_coverage|||boolean?||
|male_reference|||boolean?||
|reference_cnn|||File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|intervals_antitarget|||File?||
|intervals_target|||File?||
|normal_antitarget_coverage|||File?||
|normal_target_coverage|||File?||
|reference_coverage|||File?||
|cn_diagram|||File?||
|cn_scatter_plot|||File?||
|tumor_antitarget_coverage|||File||
|tumor_target_coverage|||File||
|tumor_bin_level_ratios|||File||
|tumor_segmented_ratios|||File||
