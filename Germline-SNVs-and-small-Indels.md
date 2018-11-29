# Germline SNVs and small Indels

## Setup
### Docker Environment
```
docker run -v `pwd`:/analysis-workflows -it mgibio/gatk-cwl:3.5.0 /bin/bash -l
```

### Change working directory
```
cd analysis-workflows/example_data/exome_workflow
```
## Haplotype Caller
```
/usr/bin/java -Xmx8g -jar /opt/GenomeAnalysisTK.jar -T HaplotypeCaller -R chr17_test.fa -I H_NJ-HCC1395-HCC1395_BL.cram -ERC GVCF -L chr17_test_genes.interval_list -o H_NJ-HCC1395-HCC1395_BL.g.vcf.gz

/usr/bin/java -Xmx8g -jar /opt/GenomeAnalysisTK.jar -T HaplotypeCaller -R chr17_test.fa -I H_NJ-HCC1395-HCC1395.cram -ERC GVCF -L chr17_test_genes.interval_list -o H_NJ-HCC1395-HCC1395.g.vcf.gz

```

### View GVCF Output
```
zgrep -v '^##' H_NJ-HCC1395-HCC1395_BL.g.vcf.gz | head
```

Potential variant sites
```
zgrep -v '^##' H_NJ-HCC1395-HCC1395_BL.g.vcf.gz | grep ',<' | head
```

## GenotypeGVCFs
```
/usr/bin/java -Xmx8g -jar /opt/GenomeAnalysisTK.jar -T GenotypeGVCFs -R chr17_test.fa --variant H_NJ-HCC1395-HCC1395_BL.g.vcf.gz -o H_NJ-HCC1395-HCC1395_BL_genotype.vcf.gz

/usr/bin/java -Xmx8g -jar /opt/GenomeAnalysisTK.jar -T GenotypeGVCFs -R chr17_test.fa --variant H_NJ-HCC1395-HCC1395.g.vcf.gz -o H_NJ-HCC1395-HCC1395_genotype.vcf.gz
```

### View VCF output with genotypes
```
zgrep -v '^##' H_NJ-HCC1395-HCC1395_BL_genotype.vcf.gz | head
```
How many potential variations in each sample?
```
zgrep -v '^##' H_NJ-HCC1395-HCC1395_BL_genotype.vcf.gz | wc -l

zgrep -v '^##' H_NJ-HCC1395-HCC1395_genotype.vcf.gz | wc -l
```

THAT'S A LOT!!! Next, annotation and filtering.