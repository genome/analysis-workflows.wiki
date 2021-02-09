
Documentation for alignment_umi_molecular.cwl
=============================================


**This page is auto-generated. Do not edit.**
# Overview


umi molecular alignment fastq workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|sequence|sequence: sequencing data and readgroup information|sequence represents the sequencing data as either FASTQs or BAMs with accompanying readgroup information. Note that in the @RG field ID and SM are required for FASTQs. For BAMs, this pipeline assumes that the RG information is already in the header. |../types/sequence_data.yml#sequence_data[]||
|sample_name|||string||
|read_structure|||string[]||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|target_intervals|||File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|aligned_cram|||File|['.crai', '^.crai']|
|adapter_histogram|||File[]||
|duplex_seq_metrics|||File[]||

# Steps

|Name|CWL Run|
| :--- | :--- |
|sequence_to_bam|[tools/sequence_to_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_sequence_to_bam.cwl)|
|alignment_workflow|[subworkflows/molecular_alignment.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_molecular_alignment.cwl)|
|bam_to_cram|[tools/bam_to_cram.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bam_to_cram.cwl)|
|index_cram|[tools/index_cram.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_cram.cwl)|
