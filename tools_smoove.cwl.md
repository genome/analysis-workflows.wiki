
Documentation for smoove.cwl
============================


**This page is auto-generated. Do not edit.**
# Overview


Run Smoove v0.1.6
# Docker Requirement


brentp/smoove@sha256:9d5098d3882df1443aae36922d36b5188af1cb9b8f83dab4a9ed041a6a8019cc
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bams||Array of bams to run through lumpy, can be single or small cohort|File[]||
|cohort_name||Used for naming the output file|string?||
|reference||Reference used to generate the bams|['string', 'File']|['.fai', '^.dict']|
|exclude_regions||Bed file used to exclude regions|File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|output_vcf|||File|['.csi']|
