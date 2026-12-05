# Disease Map Atlas — Initial Visual Notation

**Document ID:** DMAS-VIS-001  
**Version:** 0.1.0  
**Status:** Initial draft

## 1. Purpose

This document defines the initial visual notation for representing biological entities, relationships, processes, and evidence in the Disease Map Atlas.

The notation must allow users to understand disease mechanisms across molecular, cellular, tissue, organ, physiological, and clinical levels.

It must also distinguish established findings from uncertain, indirect, or conflicting evidence.

The notation is designed for interactive disease maps and may be adapted to established systems biology standards, particularly Systems Biology Graphical Notation (SBGN), where applicable.

## 2. Visual principles

1. Every visual node represents a defined entity or process.
2. Every connection represents a typed relationship.
3. Relationships must preserve their direction where direction is biologically meaningful.
4. Visual appearance must distinguish entity types.
5. Edge appearance must distinguish relationship meaning and evidential status.
6. Context and evidence must be accessible for every scientific assertion.
7. The layout must not imply causality merely through spatial proximity.
8. Unknown or incomplete information must not be represented as established fact.
9. The same entity must retain the same visual identity across disease maps.
10. Visual conventions must remain consistent throughout the Atlas.

## 3. Entity notation

| Entity type | Visual form | Suggested color | Example |
|---|---|---|---|
| Gene | Rounded rectangle | Blue | SNCA |
| Genetic variant | Rounded rectangle with variant marker | Blue | SNCA p.A53T |
| RNA / transcript | Rectangle | Light blue | SNCA transcript |
| Protein | Ellipse | Dark blue | Alpha-synuclein |
| Protein complex | Double-bordered ellipse | Dark blue | Protein complex |
| Chemical / metabolite | Hexagon | Orange | Dopamine |
| Biological process | Capsule | Green | Autophagy |
| Molecular pathway | Large rounded container | Green | Lysosomal pathway |
| Cell type | Circle | Green | Dopaminergic neuron |
| Cell state | Circle with state marker | Light green | Stressed neuron |
| Tissue | Rectangle | Amber | Nervous tissue |
| Organ | Large rectangle | Amber | Brain |
| Physiological function | Rounded hexagon | Yellow | Dopamine signaling |
| Pathological feature | Diamond | Red | Lewy body pathology |
| Phenotype / symptom | Rounded rectangle | Purple | Motor impairment |
| Biomarker | Small rectangle | Purple | Neurofilament light |
| Diagnostic test | Document-like shape | Purple | Imaging test |
| Intervention | Pill-shaped rectangle | Teal | Levodopa |
| Experimental model | Dashed-outline rectangle | Grey | Animal model |
| Unknown / unresolved entity | Dashed-outline shape | Grey | Unknown mediator |

Colors are visual aids, not biological classifications. Entity type must also be identifiable from shape, label, and metadata.

## 4. Relationship notation

Relationships are represented by connecting edges.

| Relationship meaning | Visual representation |
|---|---|
| Activates / increases | Solid arrow |
| Inhibits / decreases | Solid line with terminal bar |
| Direct physical interaction | Solid connecting line |
| Indirect influence | Dashed arrow |
| Association / correlation | Undirected dotted line |
| Proposed or hypothetical relationship | Dotted arrow |
| Translocation | Arrow with location annotation |
| Differentiation / transition | Directed arrow |
| Causes / contributes to | Directed causal arrow |
| Treatment targets entity | Directed arrow from intervention |
| Conflicting evidence | Conflict marker attached to relationship |
| Unknown direction | Undirected line |

### Relationship labels

Where needed, display the relationship type beside the edge.

Examples:

- activates
- inhibits
- phosphorylates
- binds
- increases abundance
- decreases activity
- produces
- consumes
- recruits
- damages
- protects
- contributes to
- associated with
- measured by
- treated by

A relationship must retain its full structured representation in the underlying data, even if the label is shortened in the visualization.

## 5. Relationship direction

Directed edges must indicate the source and target of a relationship.

Example:

`Gene → Protein`

This indicates that the gene is related to the production or expression of the protein, depending on the precise relationship recorded.

`Protein ┤ Process`

This indicates inhibition of the process.

`Intervention → Target`

This indicates that an intervention targets an entity. It does not automatically mean the intervention activates that target.

The visual direction must follow the defined relationship semantics rather than an assumed universal convention.

## 6. Evidence representation

Evidence must be accessible from every relationship.

The initial visualization uses the following conventions:

| Evidence status | Visual treatment |
|---|---|
| Supported relationship | Solid edge |
| Indirectly supported relationship | Dashed edge |
| Hypothesis | Dotted edge |
| Contradicted relationship | Conflict marker |
| Inconclusive relationship | Neutral grey edge |
| Insufficient evidence | Muted edge |

Edge appearance must not be treated as a substitute for evidence quality assessment.

Users must be able to open a relationship and inspect its supporting and contradicting evidence records.

## 7. Context representation

Biological relationships are context-dependent.

The visualization must allow filtering by:

- Disease
- Disease subtype
- Species
- Population
- Age
- Sex
- Disease stage
- Tissue
- Organ
- Cell type
- Cell state
- Molecular location
- Experimental model
- Intervention
- Time point
- Experimental condition

When a filter is applied, relationships that do not match the selected context should be hidden or visually distinguished.

Missing context must not be interpreted as evidence that a relationship applies universally.

## 8. Multiscale layout

The initial map layout uses the following general organization:

1. Etiology and susceptibility
2. Genetic and molecular mechanisms
3. Cellular mechanisms
4. Tissue and organ pathology
5. Physiological dysfunction
6. Clinical manifestations
7. Diagnosis and monitoring
8. Interventions and outcomes

This is an organizational convention, not a mandatory biological sequence.

Feedback loops, parallel pathways, cross-scale interactions, and bidirectional relationships must be supported.

## 9. Containers and modules

Related entities may be grouped into visual containers.

Examples:

- Molecular pathway
- Cellular process
- Tissue compartment
- Disease subtype
- Mechanistic module
- Experimental model

Containers must not imply that every included entity directly interacts with every other entity.

A container represents membership or grouping, not necessarily causality.

## 10. Visual interaction requirements

The future Atlas interface should support:

- Selecting an entity to inspect its details
- Selecting a relationship to inspect its evidence
- Expanding and collapsing pathway modules
- Filtering by disease subtype and biological context
- Showing or hiding evidence classes
- Highlighting upstream and downstream relationships
- Comparing disease subtypes
- Displaying conflicting findings
- Navigating between molecular and clinical scales
- Opening the source publication or dataset

## 11. Minimum information displayed

Every entity node should expose:

- Entity name
- Entity type
- Stable identifier, where available

Every relationship should expose:

- Source entity
- Relationship type
- Target entity
- Context
- Evidence status
- Confidence or uncertainty indicator

Full metadata should be available through an inspection panel rather than displayed permanently on the map.

## 12. Standards alignment

The Disease Map Atlas should reuse established graphical conventions where they fit.

Relevant standards include:

- Systems Biology Graphical Notation (SBGN)
- Systems Biology Markup Language (SBML)
- Biological Pathway Exchange (BioPAX)

The Atlas may define additional conventions for clinical findings, evidence provenance, disease context, and multiscale navigation.

It must not claim full compliance with a standard until the relevant conformance requirements have been implemented and tested.

## 13. Versioning

This document defines the initial visual notation, version 0.1.0.

Changes to entity shapes, relationship semantics, or evidence representation must be documented and versioned.

Visual changes must remain consistent with the canonical data model.

