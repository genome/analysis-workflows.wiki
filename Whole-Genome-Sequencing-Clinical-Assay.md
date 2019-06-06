# Background
The Whole Genome Sequencing (WGS) Clinical Assay combines the [DNA Alignment](https://github.com/genome/analysis-workflows/wiki/DNA-Alignment), [Germline SNVs and small Indels](https://github.com/genome/analysis-workflows/wiki/Germline-SNVs-and-small-Indels), and [Single Sample SVs]() workflows into one WGS pipeline. The clinical assay includes additional Quality Control (QC) metrics and easily readable reports of all filtered, annotated variants as well as ACMG genes.

# Tutorials
Insert Pipeline Overview
## Workflow Definitions
### Steps
## Workflow Execution
### Inputs
| Name | Description | Example | Required |
|------|-------------|---------|----------|
| bams ||||
| cnvkit_reference_cnn ||||
| custom_gnomad_vcf ||||
| dbsnp_vcf ||||
| emit_reference_confidence || GVCF ||
| gvcf_gq_bands || NULL ||
| intervals || chr1 .. chr22, chrX, chrY ||
| known_indels ||||
| merge_estimate_sv_distance || true ||
| merge_max_distance || 1000 ||
| merge_min_sv_size || 1 ||
| merge_same_strand || true ||
| merge_same_type || true ||
| merge_sv_pop_freq_db ||||
| mills ||||
| omni_vcf ||||
| per_base_intervals ||||
| per_target_intervals ||||
| picard_metric_accumulation_level ||||
| qc_intervals ||||
| readgroups ||||
| reference ||||
| smoove_exclude_regions ||||
| summary_intervals ||||
| sv_filter_interval_lists ||||
| sv_variants_to_table_fields || CHROM, POS, ID, REF, ALT, SVLEN, CHR2, END, POPFREQ_AF, POPFREQ_VarID, NSAMP ||
| sv_variants_to_table_genotype_fields || GT ||
| variant_reporting_intervals ||||
| variant_to_table_fields || CHROM, POS, ID, REF, ALT ||
| vep_assembly || GRCh38 ||
| vep_cache_dir ||||
| vep_plugins || ExACpLI, LoFtool, SpliceREgion, dbNSFP ||

### Outputs
|  Filename | Pipeline Step | Software | Description |
|-----------|---------------|----------|-------------|
| annotated.coding_variant_filtered.vcf.gz | | | |
| annotated.coding_variant_filtered.vcf.gz.tbi | | | |
| annotated.max_sv_pf_filtered.vcf | | | |
| annotated.vcf.gz | | | |
| annotated.vcf.gz.tbi | | | |
| annotated.vcf_summary.html | | | |
| candidateSmallIndels.vcf.gz | | | |
| candidateSmallIndels.vcf.gz.tbi | | | |
| candidateSV.vcf.gz | | | |
| candidateSV.vcf.gz.tbi | | | |
| chr##.g.vcf.gz | | | |
| chr##.g.vcf.gz.tbi | | | |
| final.AlignmentSummaryMetrics.txt | | | |
| final.antitargetcoverage.cnn | | | |
| final.bam.bigwig | | | |
| final.bam.flagstat | | | |
| final.bam.merged.NameSorted.mark_dups_metrics.txt | | | |
| final.base-clinvar-HsMetrics.txt | | | |
| final.base-clinvar-PerBaseCoverage.txt | | | |
| final.cnr | | | |
| final.cns | | | |
| final.cnvkit.vcf | | | |
| final.crai | | | |
| final.cram | | | |
| final.cram.crai | | | |
| final.InsertSizeHistogram.pdf | | | |
| final.InsertSizeMetrics.txt | | | |
| final.target-acmg_genes-HsMetrics.txt | | | |
| final.target-acmg_genes-PerTargetCoverage.txt | | | |
| final.targetcoverage.cnn | | | |
| final.target-gencode_exons-HsMetrics.txt | | | |
| final.target-gencode_exons-PerTargetCoverage.txt | | | |
| final.target-gencode_genes-HsMetrics.txt | | | |
| final.target-gencode_genes-PerTargetCoverage.txt | | | |
| final.VerifyBamId.depthSM | | | |
| final.VerifyBamId.selfSM | | | |
| GcBiasMetricsChart.pdf | | | |
| GcBiasMetricsSummary.txt | | | |
| GcBiasMetrics.txt | Alignment and QC | CollectGcBiasMetrics (Picard)  | See https://broadinstitute.github.io/picard/picard-metric-definitions.html#GcBiasMetrics  |
| intersect-acmg_genes.vcf.gz | | | |
| intersect-acmg_genes.vcf.gz.tbi | | | |
| intersect-gencode_exons.vcf.gz | | | |
| intersect-gencode_exons.vcf.gz.tbi | | | |
| intersect-gencode_genes.vcf.gz | | | |
| intersect-gencode_genes.vcf.gz.tbi | | | |
| select_variants.vcf.gz | | | |
| select_variants.vcf.gz.tbi | | | |
| sorted.vcf | | | |
| SV-smoove.genotyped.vcf.gz | | | |
| SV-smoove.genotyped.vcf.gz.csi | | | |
| tumorSV.vcf.gz | | | |
| tumorSV.vcf.gz.tbi | | | |
| variants.annotated.tsv | | | |
| WgsMetrics.txt | | | |



# Known Issues