
Documentation for bisulfite_qc.cwl
==================================


**This page is auto-generated. Do not edit.**
# Overview


Bisulfite QC tools
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|bam|||File||
|reference|||string||
|QCannotation|||File||
|output_dir|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|QC_directory|||Directory||

# Steps

|Name|CWL Run|
| :--- | :--- |
|bisulfite_conversion|[tools/bisulfite_qc_conversion.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bisulfite_qc_conversion.cwl)|
|mapping_summary|[tools/bisulfite_qc_mapping_summary.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bisulfite_qc_mapping_summary.cwl)|
|cpg_retention_distribution|[tools/bisulfite_qc_cpg_retention_distribution.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bisulfite_qc_cpg_retention_distribution.cwl)|
|coverage_stats|[tools/bisulfite_qc_coverage_stats.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bisulfite_qc_coverage_stats.cwl)|
|gather_to_sub_directory|[tools/gather_to_sub_directory.cwl](https://github.com/genome/analysis-workflows/wiki/tools_gather_to_sub_directory.cwl)|
