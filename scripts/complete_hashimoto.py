import json
from pathlib import Path
from datetime import date

MAP_PATH = Path("diseases/hashimoto-thyroiditis.json")
data = json.loads(MAP_PATH.read_text(encoding="utf-8"))

# Existing records are never overwritten.
def add_records(section, records):
    existing = {item["id"]: item for item in data.get(section, [])}
    added = 0

    for record in records:
        rid = record["id"]
        if rid in existing:
            if existing[rid] != record:
                raise ValueError(
                    f"ID conflict in {section}: {rid}\n"
                    "Existing record differs. No files have been written."
                )
            continue

        data.setdefault(section, []).append(record)
        existing[rid] = record
        added += 1

    return added


HUMAN = "DMC-HT-HUMAN"
THYROID = "DMC-HT-THYROID"
CLINICAL = "DMC-HT-CLINICAL"
DIAGNOSTIC = "DMC-HT-DIAGNOSTIC"
TREATMENT = "DMC-HT-TREATMENT"

# -------------------------------------------------------------------
# CONTEXTS
# -------------------------------------------------------------------

contexts = [
    {
        "id": CLINICAL,
        "disease_ref": "DME-HASHIMOTO",
        "species": "Homo sapiens",
        "population": "People with Hashimoto thyroiditis",
        "condition": "Clinical manifestations and thyroid functional states",
        "field_status": {
            "age": "not_reported",
            "sex": "not_reported",
            "disease_stage": "not_reported"
        },
        "notes": "Clinical manifestations and functional outcomes vary between individuals."
    },
    {
        "id": DIAGNOSTIC,
        "disease_ref": "DME-HASHIMOTO",
        "species": "Homo sapiens",
        "population": "People undergoing evaluation for suspected thyroid dysfunction or autoimmune thyroiditis",
        "condition": "Clinical laboratory testing and thyroid imaging",
        "field_status": {
            "age": "not_reported",
            "sex": "not_reported",
            "disease_stage": "not_reported"
        },
        "notes": "Interpret laboratory results using appropriate assay-specific and population-specific reference intervals."
    },
    {
        "id": TREATMENT,
        "disease_ref": "DME-HASHIMOTO",
        "species": "Homo sapiens",
        "population": "People with primary hypothyroidism associated with Hashimoto thyroiditis",
        "condition": "Thyroid hormone replacement and biochemical monitoring",
        "field_status": {
            "age": "not_reported",
            "sex": "not_reported",
            "disease_stage": "not_reported"
        },
        "notes": "Treatment decisions depend on thyroid function, clinical circumstances, age, pregnancy status, and other individual factors."
    },
    {
        "id": "DMC-HT-PREGNANCY",
        "disease_ref": "DME-HASHIMOTO",
        "species": "Homo sapiens",
        "population": "Pregnant people with thyroid autoimmunity or thyroid dysfunction",
        "condition": "Pregnancy-specific thyroid assessment and management",
        "field_status": {
            "age": "not_reported",
            "sex": "not_applicable",
            "disease_stage": "not_reported"
        },
        "notes": "Pregnancy requires pregnancy-specific interpretation of thyroid function and clinical management."
    }
]

# -------------------------------------------------------------------
# ENTITIES
# -------------------------------------------------------------------

entity_specs = [
    ("DME-GENETIC-SUSCEPTIBILITY", "risk_factor",
     "Genetic susceptibility to autoimmune thyroid disease",
     "Inherited genetic variation can contribute to susceptibility to autoimmune thyroid disease."),

    ("DME-FAMILY-HISTORY", "risk_factor",
     "Family history of autoimmune thyroid disease",
     "A family history can indicate shared genetic and environmental susceptibility."),

    ("DME-FEMALE-SEX", "risk_factor",
     "Female sex",
     "Hashimoto thyroiditis is more frequently diagnosed in women; this is an epidemiological association, not a sufficient cause."),

    ("DME-IODINE-EXCESS", "risk_factor",
     "Excessive iodine exposure",
     "High iodine exposure has been associated with thyroid autoimmunity in susceptible populations; effects depend on exposure and context."),

    ("DME-FATIGUE", "symptom",
     "Fatigue",
     "A nonspecific symptom that may occur in hypothyroidism."),

    ("DME-COLD-INTOLERANCE", "symptom",
     "Cold intolerance",
     "Increased sensitivity to cold that may occur with thyroid hormone deficiency."),

    ("DME-CONSTIPATION", "symptom",
     "Constipation",
     "Reduced bowel motility may contribute to constipation in hypothyroidism."),

    ("DME-WEIGHT-GAIN", "symptom",
     "Weight gain",
     "Weight gain can occur in hypothyroidism but is nonspecific."),

    ("DME-DRY-SKIN", "symptom",
     "Dry skin",
     "A possible manifestation of thyroid hormone deficiency."),

    ("DME-HAIR-CHANGES", "symptom",
     "Hair changes",
     "Hair thinning or coarse hair may occur in hypothyroidism."),

    ("DME-BRADYCARDIA", "clinical_finding",
     "Bradycardia",
     "A slower-than-expected heart rate that may occur in clinically significant hypothyroidism."),

    ("DME-GOITER", "clinical_finding",
     "Goiter",
     "Enlargement of the thyroid gland, which may occur in Hashimoto thyroiditis."),

    ("DME-THYROID-FUNCTION-TEST", "diagnostic_test",
     "Thyroid function testing",
     "Laboratory assessment of thyroid function, commonly including TSH and free T4."),

    ("DME-TSH-TEST", "diagnostic_test",
     "Serum TSH measurement",
     "Measurement of circulating thyroid-stimulating hormone."),

    ("DME-FT4-TEST", "diagnostic_test",
     "Serum free T4 measurement",
     "Measurement of circulating unbound thyroxine."),

    ("DME-TPOAB-TEST", "diagnostic_test",
     "Thyroid peroxidase antibody test",
     "Measurement of circulating antibodies directed against thyroid peroxidase."),

    ("DME-TGAB-TEST", "diagnostic_test",
     "Thyroglobulin antibody test",
     "Measurement of circulating antibodies directed against thyroglobulin."),

    ("DME-THYROID-ULTRASOUND", "diagnostic_test",
     "Thyroid ultrasound",
     "Imaging used to assess thyroid structure, including gland size, echotexture, and nodules."),

    ("DME-LEVOTHYROXINE", "intervention",
     "Levothyroxine",
     "Synthetic thyroxine used as thyroid hormone replacement in hypothyroidism."),

    ("DME-BETA-BLOCKER", "intervention",
     "Beta-adrenergic blocker",
     "A class of medicines that may be used for symptomatic control of adrenergic symptoms during transient thyrotoxicosis."),

    ("DME-CELIAC-DISEASE", "disease",
     "Celiac disease",
     "An immune-mediated disorder triggered by dietary gluten and associated with autoimmune thyroid disease."),

    ("DME-TYPE1-DIABETES", "disease",
     "Type 1 diabetes mellitus",
     "An autoimmune disease that can coexist with autoimmune thyroid disease."),

    ("DME-PERNICIOUS-ANEMIA", "disease",
     "Pernicious anemia",
     "An autoimmune condition associated with vitamin B12 deficiency and autoimmune gastritis."),

    ("DME-THYROID-HORMONE-DEFICIENCY", "physiological_dysfunction",
     "Thyroid hormone deficiency",
     "Insufficient circulating thyroid hormone availability for normal physiological requirements."),

    ("DME-THYROTOXIC-SYMPTOMS", "phenotype",
     "Transient thyrotoxic manifestations",
     "Symptoms caused by temporary release of stored thyroid hormones during inflammatory thyroid injury."),

    ("DME-THYROID-STRUCTURAL-CHANGE", "pathological_feature",
     "Structural changes of the thyroid gland",
     "Ultrasound or pathological changes may include heterogeneous echotexture and reduced echogenicity."),

    ("DME-THYROID-FUNCTION-MONITORING", "biological_process",
     "Thyroid function monitoring",
     "Longitudinal assessment of thyroid function using biochemical testing.")
]

entities = [
    {
        "id": eid,
        "entity_type": etype,
        "name": name,
        "description": description,
        "status": "draft",
        "domains": (
            ["D02", "D08"] if etype == "risk_factor"
            else ["D09"] if etype in ("symptom", "phenotype", "clinical_finding")
            else ["D10"] if etype == "diagnostic_test"
            else ["D11"] if etype == "intervention"
            else ["D03", "D09"] if etype == "disease"
            else ["D06", "D07"]
        )
    }
    for eid, etype, name, description in entity_specs
]

# -------------------------------------------------------------------
# EVIDENCE
# -------------------------------------------------------------------

evidence = [
    {
        "id": "DMEV-HT-011",
        "source": {
            "source_type": "publication",
            "title": "Hashimoto thyroiditis: an evidence-based guide to etiology, diagnosis and treatment",
            "authors": ["Joanna Klubo-Gwiezdzinska", "Leonard Wartofsky"],
            "publication_year": 2022,
            "journal": "Polish Archives of Internal Medicine",
            "doi": "10.20452/pamw.16222",
            "pmid": "35243857",
            "pmcid": "PMC9478900",
            "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9478900/"
        },
        "finding": "Reviews genetic and environmental susceptibility, immune mechanisms, clinical functional states, diagnostic approaches, associated conditions, and management of Hashimoto thyroiditis.",
        "interpretation": "supports",
        "evidence_class": "narrative_review",
        "organism": "Homo sapiens",
        "model": "Clinical and mechanistic literature review",
        "method": "Narrative synthesis of published clinical and experimental studies",
        "context_refs": [HUMAN, CLINICAL, DIAGNOSTIC, TREATMENT, "DMC-HT-PREGNANCY"],
        "relationship_refs": [],
        "limitations": [
            "Narrative review; underlying studies vary in design and quality.",
            "Associations with environmental exposures do not establish causation.",
            "Clinical recommendations should be interpreted alongside current guidelines."
        ],
        "quality_assessment": {
            "quality_level": "not_assessed",
            "assessment_notes": "Evidence record has not undergone independent formal quality appraisal."
        },
        "curation": {
            "status": "unreviewed",
            "notes": "Source metadata recorded; individual claims require curator review."
        }
    },
    {
        "id": "DMEV-HT-012",
        "source": {
            "source_type": "other",
            "title": "Hashimoto's Disease",
            "url": "https://www.niddk.nih.gov/health-information/endocrine-diseases/hashimotos-disease"
        },
        "finding": "Describes clinical assessment and blood testing for thyroid hormones, TSH, and thyroid peroxidase antibodies; ultrasound may be considered when clinical suspicion remains despite negative antibodies.",
        "interpretation": "supports",
        "evidence_class": "expert_consensus",
        "organism": "Homo sapiens",
        "model": "Clinical health information",
        "method": "Evidence-informed clinical information resource",
        "context_refs": [HUMAN, CLINICAL, DIAGNOSTIC],
        "relationship_refs": [],
        "limitations": [
            "Patient information resource rather than a primary research study.",
            "Does not provide an individual diagnostic algorithm for every clinical context."
        ],
        "quality_assessment": {
            "quality_level": "not_assessed"
        },
        "curation": {
            "status": "unreviewed"
        }
    },
    {
        "id": "DMEV-HT-013",
        "source": {
            "source_type": "expert_consensus",
            "title": "Hashimoto's Thyroiditis",
            "url": "https://www.thyroid.org/hashimotos-thyroiditis/"
        },
        "finding": "Describes the variable presentation of Hashimoto thyroiditis, diagnosis using thyroid function and antibody testing, the possible role of ultrasound, and monitoring of TSH rather than repeated antibody measurements.",
        "interpretation": "supports",
        "evidence_class": "expert_consensus",
        "organism": "Homo sapiens",
        "model": "Clinical patient guidance",
        "method": "Professional society educational guidance",
        "context_refs": [HUMAN, CLINICAL, DIAGNOSTIC],
        "relationship_refs": [],
        "limitations": [
            "Educational guidance; not a primary clinical trial.",
            "Clinical decisions require individual assessment."
        ],
        "quality_assessment": {
            "quality_level": "not_assessed"
        },
        "curation": {
            "status": "unreviewed"
        }
    },
    {
        "id": "DMEV-HT-014",
        "source": {
            "source_type": "guideline",
            "title": "Thyroid disease: assessment and management",
            "publication_year": 2019,
            "journal": "National Institute for Health and Care Excellence",
            "url": "https://www.nice.org.uk/guidance/ng145/chapter/recommendations"
        },
        "finding": "Recommends levothyroxine as first-line treatment for primary hypothyroidism, TSH-based monitoring during treatment, and context-dependent consideration of treatment for subclinical hypothyroidism. Recommends against routinely repeating TPO antibody measurements in adults.",
        "interpretation": "supports",
        "evidence_class": "clinical_guideline",
        "organism": "Homo sapiens",
        "model": "Clinical practice guideline",
        "method": "Evidence review and guideline recommendation development",
        "context_refs": [CLINICAL, DIAGNOSTIC, TREATMENT],
        "relationship_refs": [],
        "limitations": [
            "Guideline recommendations are jurisdiction-specific.",
            "Recommendations may be updated; check the current guideline before clinical use.",
            "Not every recommendation applies to pregnancy or every special population."
        ],
        "quality_assessment": {
            "quality_level": "not_assessed",
            "assessment_notes": "Guideline methodology has not been independently appraised within this map."
        },
        "curation": {
            "status": "unreviewed"
        }
    }
]

# -------------------------------------------------------------------
# RELATIONSHIPS
# -------------------------------------------------------------------

relationship_specs = [
    ("DME-GENETIC-SUSCEPTIBILITY", "DME-HASHIMOTO", "predisposes_to",
     "Genetic susceptibility contributes to the probability of developing Hashimoto thyroiditis.", "DMEV-HT-011", HUMAN, 0.75),

    ("DME-FAMILY-HISTORY", "DME-HASHIMOTO", "associated_with",
     "Family history is associated with increased susceptibility to autoimmune thyroid disease.", "DMEV-HT-011", HUMAN, 0.65),

    ("DME-FEMALE-SEX", "DME-HASHIMOTO", "associated_with",
     "Hashimoto thyroiditis is more frequently observed in women.", "DMEV-HT-011", HUMAN, 0.85),

    ("DME-IODINE-EXCESS", "DME-HASHIMOTO", "associated_with",
     "Excessive iodine exposure has been associated with autoimmune thyroid disease in susceptible populations.", "DMEV-HT-011", HUMAN, 0.65),

    ("DME-HASHIMOTO", "DME-GOITER", "manifests_as",
     "Thyroid enlargement may occur in Hashimoto thyroiditis but is not present in every patient.", "DMEV-HT-011", CLINICAL, 0.75),

    ("DME-OVERT-HYPOTHYROIDISM", "DME-THYROID-HORMONE-DEFICIENCY", "characterized_by",
     "Overt primary hypothyroidism is characterized by thyroid hormone deficiency with elevated TSH in the usual primary thyroid failure pattern.", "DMEV-HT-011", CLINICAL, 0.95),

    ("DME-THYROID-HORMONE-DEFICIENCY", "DME-FATIGUE", "manifests_as",
     "Thyroid hormone deficiency may manifest with fatigue.", "DMEV-HT-011", CLINICAL, 0.75),

    ("DME-THYROID-HORMONE-DEFICIENCY", "DME-COLD-INTOLERANCE", "manifests_as",
     "Thyroid hormone deficiency may manifest with cold intolerance.", "DMEV-HT-011", CLINICAL, 0.8),

    ("DME-THYROID-HORMONE-DEFICIENCY", "DME-CONSTIPATION", "manifests_as",
     "Thyroid hormone deficiency may contribute to constipation.", "DMEV-HT-011", CLINICAL, 0.75),

    ("DME-THYROID-HORMONE-DEFICIENCY", "DME-WEIGHT-GAIN", "manifests_as",
     "Thyroid hormone deficiency may contribute to weight gain.", "DMEV-HT-011", CLINICAL, 0.65),

    ("DME-THYROID-HORMONE-DEFICIENCY", "DME-DRY-SKIN", "manifests_as",
     "Dry skin may occur in hypothyroidism.", "DMEV-HT-011", CLINICAL, 0.75),

    ("DME-THYROID-HORMONE-DEFICIENCY", "DME-HAIR-CHANGES", "manifests_as",
     "Hair changes may occur in hypothyroidism.", "DMEV-HT-011", CLINICAL, 0.65),

    ("DME-THYROID-HORMONE-DEFICIENCY", "DME-BRADYCARDIA", "manifests_as",
     "Bradycardia may occur in clinically significant hypothyroidism.", "DMEV-HT-011", CLINICAL, 0.7),

    ("DME-THYROID-FUNCTION-TEST", "DME-TSH-TEST", "part_of",
     "TSH measurement is a component of thyroid function testing.", "DMEV-HT-012", DIAGNOSTIC, 0.95),

    ("DME-THYROID-FUNCTION-TEST", "DME-FT4-TEST", "part_of",
     "Free T4 measurement is a component of thyroid function testing.", "DMEV-HT-012", DIAGNOSTIC, 0.95),

    ("DME-TSH", "DME-TSH-TEST", "measured_by",
     "Circulating TSH is measured using a serum TSH assay.", "DMEV-HT-012", DIAGNOSTIC, 0.95),

    ("DME-FT4", "DME-FT4-TEST", "measured_by",
     "Circulating free T4 is measured using a free thyroxine assay.", "DMEV-HT-012", DIAGNOSTIC, 0.95),

    ("DME-TPOAB", "DME-TPOAB-TEST", "measured_by",
     "Anti-TPO antibodies are detected using a thyroid peroxidase antibody assay.", "DMEV-HT-012", DIAGNOSTIC, 0.95),

    ("DME-TGAB", "DME-TGAB-TEST", "measured_by",
     "Anti-thyroglobulin antibodies are detected using a thyroglobulin antibody assay.", "DMEV-HT-011", DIAGNOSTIC, 0.9),

    ("DME-HASHIMOTO", "DME-TPOAB", "associated_with",
     "Anti-TPO antibody positivity is strongly associated with Hashimoto thyroiditis but is not, by itself, a measure of thyroid functional status.", "DMEV-HT-011", DIAGNOSTIC, 0.95),

    ("DME-HASHIMOTO", "DME-THYROID-ULTRASOUND", "diagnosed_by",
     "Ultrasound may support assessment in selected cases, including diagnostic uncertainty or suspected seronegative disease; it is not required in every case.", "DMEV-HT-012", DIAGNOSTIC, 0.75),

    ("DME-THYROID-STRUCTURAL-CHANGE", "DME-THYROID-ULTRASOUND", "measured_by",
     "Thyroid structural changes can be assessed using ultrasound imaging.", "DMEV-HT-012", DIAGNOSTIC, 0.9),

    ("DME-LEVOTHYROXINE", "DME-OVERT-HYPOTHYROIDISM", "treats",
     "Levothyroxine is thyroid hormone replacement used to treat primary hypothyroidism.", "DMEV-HT-014", TREATMENT, 0.98),

    ("DME-LEVOTHYROXINE", "DME-SUBCLINICAL-HYPOTHYROIDISM", "treats",
     "Levothyroxine may be considered for selected people with subclinical hypothyroidism according to biochemical results and clinical context.", "DMEV-HT-014", TREATMENT, 0.85),

    ("DME-BETA-BLOCKER", "DME-THYROTOXIC-SYMPTOMS", "ameliorates",
     "Beta blockers may provide symptomatic control during transient thyrotoxic manifestations.", "DMEV-HT-011", TREATMENT, 0.75),

    ("DME-CELIAC-DISEASE", "DME-HASHIMOTO", "associated_with",
     "Celiac disease and autoimmune thyroid disease can coexist.", "DMEV-HT-011", HUMAN, 0.75),

    ("DME-TYPE1-DIABETES", "DME-HASHIMOTO", "associated_with",
     "Type 1 diabetes and autoimmune thyroid disease can coexist as autoimmune conditions.", "DMEV-HT-011", HUMAN, 0.75),

    ("DME-PERNICIOUS-ANEMIA", "DME-HASHIMOTO", "associated_with",
     "Pernicious anemia and autoimmune thyroid disease can coexist.", "DMEV-HT-011", HUMAN, 0.7),

    ("DME-TSH-TEST", "DME-THYROID-FUNCTION-MONITORING", "participates_in",
     "TSH measurement is used in longitudinal monitoring of thyroid function.", "DMEV-HT-014", TREATMENT, 0.95),

    ("DME-FT4-TEST", "DME-THYROID-FUNCTION-MONITORING", "participates_in",
     "Free T4 measurement may complement TSH monitoring in selected clinical circumstances.", "DMEV-HT-014", TREATMENT, 0.9),

    ("DME-THYROID-FUNCTION-MONITORING", "DME-LEVOTHYROXINE", "modifies",
     "Thyroid function monitoring informs adjustment of thyroid hormone replacement.", "DMEV-HT-014", TREATMENT, 0.9),

    ("DME-TPOAB-TEST", "DME-THYROID-FUNCTION-MONITORING", "not_a_relationship",
     "Placeholder",
     "DMEV-HT-013", DIAGNOSTIC, 0.1)
]

# The final tuple above is intentionally excluded: the schema has no
# relationship type for 'not a monitoring test'. The evidence record
# below captures the distinction in its finding and limitations.
relationship_specs = relationship_specs[:-1]

relationships = []
for index, (source, target, rtype, description, ev, ctx, confidence) in enumerate(
    relationship_specs, start=34
):
    relationships.append({
        "id": f"DMR-HT-{index:03d}",
        "source_id": source,
        "target_id": target,
        "relationship_type": rtype,
        "description": description,
        "qualifiers": {
            "polarity": "positive",
            "directionality": "directed",
            "directness": "unknown",
            "necessity": "not_assessed",
            "sufficiency": "not_assessed",
            "temporal_order": "unknown",
            "confidence": confidence
        },
        "context_refs": [ctx],
        "evidence_refs": [ev],
        "status": "proposed",
        "domains": ["D09", "D10", "D11"]
    })

# Attach the new relationship references to the evidence records.
for ev in evidence:
    ev["relationship_refs"] = [
        rel["id"] for rel in relationships
        if ev["id"] in rel["evidence_refs"]
    ]

# -------------------------------------------------------------------
# PROCESSES
# -------------------------------------------------------------------

processes = [
    {
        "id": "DME-HT-CLINICAL-ASSESSMENT",
        "name": "Clinical assessment of Hashimoto thyroiditis",
        "process_type": "physiological_process",
        "description": "Clinical evaluation integrating history, examination, thyroid function tests, and thyroid autoantibodies, with imaging in selected cases.",
        "participant_refs": [
            "DME-HASHIMOTO", "DME-TSH", "DME-T4", "DME-TPOAB",
            "DME-THYROID-FUNCTION-TEST", "DME-THYROID-ULTRASOUND"
        ],
        "steps": [
            {
                "step_id": "HT-ASSESS-1",
                "description": "Assess symptoms, history, and thyroid examination.",
                "participant_refs": ["DME-HASHIMOTO", "DME-GOITER"]
            },
            {
                "step_id": "HT-ASSESS-2",
                "description": "Measure TSH and, when indicated, free thyroid hormone concentrations.",
                "participant_refs": ["DME-TSH", "DME-T4", "DME-THYROID-FUNCTION-TEST"]
            },
            {
                "step_id": "HT-ASSESS-3",
                "description": "Assess thyroid autoantibodies when clinically indicated.",
                "participant_refs": ["DME-TPOAB", "DME-TGAB"]
            },
            {
                "step_id": "HT-ASSESS-4",
                "description": "Use thyroid ultrasound selectively when structural assessment or diagnostic clarification is needed.",
                "participant_refs": ["DME-THYROID-ULTRASOUND"]
            }
        ],
        "context_refs": [DIAGNOSTIC],
        "evidence_refs": ["DMEV-HT-012", "DMEV-HT-013"],
        "status": "proposed"
    },
    {
        "id": "DME-HT-THYROID-REPLACEMENT",
        "name": "Thyroid hormone replacement and monitoring",
        "process_type": "physiological_process",
        "description": "Replacement of deficient thyroid hormone with levothyroxine and follow-up using thyroid function measurements.",
        "participant_refs": [
            "DME-LEVOTHYROXINE", "DME-OVERT-HYPOTHYROIDISM",
            "DME-TSH-TEST", "DME-FT4-TEST",
            "DME-THYROID-FUNCTION-MONITORING"
        ],
        "inputs": [
            {"entity_ref": "DME-LEVOTHYROXINE", "role": "replacement hormone"}
        ],
        "outputs": [
            {"entity_ref": "DME-EUTHYROID-STATE", "role": "treatment goal when achievable"}
        ],
        "steps": [
            {
                "step_id": "HT-TREAT-1",
                "description": "Determine whether thyroid hormone replacement is indicated.",
                "participant_refs": ["DME-OVERT-HYPOTHYROIDISM"]
            },
            {
                "step_id": "HT-TREAT-2",
                "description": "Administer and individualize levothyroxine treatment.",
                "participant_refs": ["DME-LEVOTHYROXINE"]
            },
            {
                "step_id": "HT-TREAT-3",
                "description": "Monitor thyroid function and adjust treatment according to clinical context.",
                "participant_refs": ["DME-TSH-TEST", "DME-FT4-TEST"]
            }
        ],
        "context_refs": [TREATMENT],
        "evidence_refs": ["DMEV-HT-014"],
        "status": "proposed"
    },
    {
        "id": "DME-HT-CLINICAL-MONITORING",
        "name": "Monitoring thyroid function in euthyroid autoimmune thyroiditis",
        "process_type": "physiological_process",
        "description": "Periodic assessment of thyroid function in people with thyroid autoimmunity who do not currently have biochemical hypothyroidism.",
        "participant_refs": [
            "DME-HASHIMOTO", "DME-EUTHYROID-STATE",
            "DME-TSH-TEST", "DME-THYROID-FUNCTION-MONITORING"
        ],
        "steps": [
            {
                "step_id": "HT-MONITOR-1",
                "description": "Establish baseline thyroid function.",
                "participant_refs": ["DME-TSH-TEST", "DME-FT4-TEST"]
            },
            {
                "step_id": "HT-MONITOR-2",
                "description": "Repeat thyroid function testing at an interval appropriate to the person's clinical context.",
                "participant_refs": ["DME-THYROID-FUNCTION-MONITORING"]
            }
        ],
        "context_refs": [CLINICAL],
        "evidence_refs": ["DMEV-HT-011", "DMEV-HT-013"],
        "status": "proposed"
    }
]

# -------------------------------------------------------------------
# KNOWLEDGE GAPS
# -------------------------------------------------------------------

knowledge_gaps = [
    {
        "id": "DMG-HT-003",
        "description": "The relative contribution of individual genetic variants, gene-environment interactions, and epigenetic regulation to disease initiation and progression remains incompletely resolved.",
        "related_entity_refs": [
            "DME-GENETIC-SUSCEPTIBILITY", "DME-IODINE-EXCESS",
            "DME-HASHIMOTO"
        ],
        "related_relationship_refs": ["DMR-HT-034", "DMR-HT-037"],
        "priority": "high",
        "notes": "Associations should not be treated as deterministic predictors of disease."
    },
    {
        "id": "DMG-HT-004",
        "description": "The factors determining whether an individual remains euthyroid, develops subclinical hypothyroidism, or progresses to overt hypothyroidism require better longitudinal characterization.",
        "related_entity_refs": [
            "DME-EUTHYROID-STATE", "DME-SUBCLINICAL-HYPOTHYROIDISM",
            "DME-OVERT-HYPOTHYROIDISM", "DME-TPOAB"
        ],
        "related_relationship_refs": [],
        "priority": "high",
        "notes": "Progression is variable and should not be represented as an inevitable sequence."
    },
    {
        "id": "DMG-HT-005",
        "description": "The clinical value of additional biomarkers beyond TSH, free T4, and thyroid autoantibodies for predicting disease progression and patient-important outcomes remains uncertain.",
        "related_entity_refs": [
            "DME-TSH", "DME-T4", "DME-TPOAB",
            "DME-THYROID-FUNCTION-TEST"
        ],
        "related_relationship_refs": [],
        "priority": "medium",
        "notes": "Candidate biomarkers require validation in prospective clinical cohorts."
    },
    {
        "id": "DMG-HT-006",
        "description": "The mechanisms linking autoimmune thyroid disease with other autoimmune conditions, and the best strategies for risk-based comorbidity assessment, remain incompletely defined.",
        "related_entity_refs": [
            "DME-CELIAC-DISEASE", "DME-TYPE1-DIABETES",
            "DME-PERNICIOUS-ANEMIA", "DME-HASHIMOTO"
        ],
        "related_relationship_refs": ["DMR-HT-059", "DMR-HT-060", "DMR-HT-061"],
        "priority": "medium",
        "notes": "Co-occurrence does not establish direct causation between the diseases."
    }
]

# -------------------------------------------------------------------
# APPLY ADDITIONS
# -------------------------------------------------------------------

counts = {}
counts["contexts"] = add_records("contexts", contexts)
counts["entities"] = add_records("entities", entities)
counts["evidence"] = add_records("evidence", evidence)
counts["relationships"] = add_records("relationships", relationships)
counts["processes"] = add_records("processes", processes)
counts["knowledge_gaps"] = add_records("knowledge_gaps", knowledge_gaps)

# Update map scope and date.
scope = set(data.get("scope", []))
scope.update([
    "etiology", "molecular", "cellular", "tissue", "organ",
    "physiological", "clinical", "diagnostic",
    "therapeutic", "knowledge_gaps"
])
data["scope"] = sorted(scope)

data["updated"] = date.today().isoformat()

# Increment patch version.
version = data.get("version", "0.1.0")
major, minor, patch = map(int, version.split("."))
data["version"] = f"{major}.{minor}.{patch + 1}"

# Write only after all records have been prepared successfully.
MAP_PATH.write_text(
    json.dumps(data, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8"
)

print("\nHashimoto map update complete.")
print("New records added:")
for section, count in counts.items():
    print(f"  {section}: {count}")

print("\nCurrent totals:")
for section in [
    "entities", "relationships", "evidence",
    "contexts", "processes", "knowledge_gaps"
]:
    print(f"  {section}: {len(data.get(section, []))}")

print(f"\nMap version: {data['version']}")
print(f"Updated: {data['updated']}")
