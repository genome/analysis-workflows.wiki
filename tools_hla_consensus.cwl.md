
Documentation for hla_consensus.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


Script to create consensus from optitype and clinical HLA typing
# Docker Requirement


python:3.7.4-slim-buster
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|optitype_calls|||string[]||
|clinical_calls|||string[]?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|consensus_alleles|||string[]||
|hla_call_files|||Directory||
