
Documentation for bisulfite_qc_coverage_stats.cwl
=================================================


**This page is auto-generated. Do not edit.**
# Overview


Biscuit QC: Bisulfite conversion rate.
# Docker Requirement


mgibio/biscuit:0.3.8.2
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|bam|||File||
|reference|||string||
|QCannotation|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bga_bed|||File||
|cov_dist|||File||
|bga_bed_dup|||File||
|dup_report|||File||
|cpg_bed|||File||
|cov_dist_cpg|||File||
|cpg_dist|||File||
