
Documentation for gatk_haplotype_caller.cwl
===========================================


**This page is auto-generated. Do not edit.**
# Overview


GATK HaplotypeCaller
# Docker Requirement


mgibio/gatk-cwl:3.5.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File|['^.bai']|
|emit_reference_confidence|||string||
|gvcf_gq_bands|||{'type': 'array', 'items': 'string', 'inputBinding': {'prefix': '-GQB'}}||
|intervals|||{'type': 'array', 'items': 'string', 'inputBinding': {'prefix': '-L'}}||
|dbsnp_vcf|||File?|['.tbi']|
|contamination_fraction|||string?||
|output_file_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|gvcf|||File|['.tbi']|
