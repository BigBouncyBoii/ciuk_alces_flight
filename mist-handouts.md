# CIUK 2026 Student Cluster Challenge — MIST handouts

Transcribed from the [11-page scan](2026-12-03%2014-08.pdf). The headings below give the PDF page number. Printed page labels are retained, including “CAL - 3 of 2” on page 3. The MIST masthead reads “Moosebird Institute of Supercomputing Technology”. Continuation pages carry the Alces Flight logo. All pages carry the notice “©2026 ConcertIM Limited. All rights reserved.”

## Page 1 — Equipment and Connection Guide

*CAL - 1 of 2*

**MIST Technical Operations**

Each team is allocated one server retrieved from the MIST campus. The equipment was cutting-edge when it was installed, but is now dirty, rusty and fragile after being retrieved from the decommissioned site. **Be careful** as you move and connect the equipment - this is **heavy industrial equipment** with **sharp edges**; don’t move the servers once they are powered on, **keep liquids away** from your table and be **careful of trip hazards**.

### 1. Equipment inventory

Your team will be provided with:

- 1 × 1U dual-CPU institute research server
- 1 × Wi-Fi router with USB power cable
- 1 × RJ45 network cable
- 1 × password slip for your router
- Associated power cables
- MIST investigation materials

You may also make use of your own laptops, phones, cables and other accessories.

### 2. The rescued software environment

The eight servers rescued from the MIST campus contain an identical virtualised copy of the MIST HPC cluster login node and three compute node images. The cluster compute nodes are connected with a virtual Ethernet network providing a private network address space which isolates the nodes from campus. The cluster contains all the old user accounts, files, job-scripts and log information from when the institute was still running - your cluster user has been provided with access to this archive to allow investigation to be performed.

*Diagram labels: MIST, Central HPC, Departmental Service, Cloud Research, Planned Solution.*

## Page 2 — Connecting your equipment

*CAL - 2 of 2*

The only changes made to the cluster since it was last in operation was to apply security updates to make sure the environment is safe for you to use. Everything else should be exactly how the team left it. Each team has access to one server with a copy of the production MIST cluster - we have a spare machine should yours suffer catastrophic failure, but that would mean starting again from the beginning!

### 3. Connecting your equipment

- Position your server securely at your allocated team table.
- Connect the two server power cable, and position all cables safely to avoid accidental disconnection or trip hazards.
- Connect the **LAN** port of your Wi-Fi router to **NIC port 1** on your server using an RJ45 network cable. The correct port is indicated with a **small round red sticker** above it - do not force cables into the wrong port as snapping bits off the server is likely to reduce your score.
- Connect the USB power cable from your Wi-Fi router to a server USB port.
- Switch on your server and allow it to complete its startup process - this may take up to 5 minutes.
- Your server contains one login node and three compute node images rescued from the campus - these will be auto-started when you power on the server to form your research HPC cluster.

**Do not disconnect your Wi-Fi router during the competition. Doing so will interrupt your team's connection to the computing environment.**

### 4. Establishing network access

Whilst your server starts up, connect your laptops to your allocated team Wi-Fi network using the supplied password slip.

Keep your Wi-Fi password secure. Each team has its own computing environment and must not access another team's equipment or network.

You do not need to modify your Wi-Fi router configuration or the server management interface.

### 5. Accessing MIST login node

Open a terminal application on your laptop and connect to the MIST computing environment using SSH:

```sh
ssh miststudent@10.0.0.11
```

## Page 3 — First login and team access

*CAL - 3 of 2*

On your first connection, you may be prompted to accept the server’s SSH host key by entering “y” or “yes”.

Enter the **miststudent** account password provided by the challenge organisers.

Once successfully connected, you should see the MIST welcome message and your command prompt.

### 6. Before you begin

Ensure that every member of your team can access the computing environment.

If you experience any connection difficulties, notify a challenge organiser. Do not attempt to reconfigure the server or network equipment.

*Moosebird Institute of Supercomputing and Technology*

*Established 1978. Decommissioned 2021. **Still running.***

## Page 4 — A History of MIST

*INT-A - 1 of 6*

An official historical publication prepared by MIST Control.

### A Proud History of Computational Excellence

For more than four decades, the Moosebird Institute of Supercomputing and Technology (MIST) held a distinguished, if occasionally overlooked, place in scientific computing.

Founded in 1978, MIST began with an ambitious objective: to give researchers access to computational resources that could tackle problems ordinary computers simply could not manage.

Over the years, the institute supported a wide range of scientific activities, developed specialist computing expertise and acquired an impressive collection of increasingly temperamental hardware.

Its staff were known for their dedication, ingenuity and willingness to keep systems operational long after manufacturers stopped answering the telephone.

The institute's unofficial motto, *Heri functionavit* — Latin for "It worked yesterday" — became particularly popular among the systems administration team.

Nobody is entirely sure who coined it. Several people have claimed responsibility.

### A Roman History?

The Moosebird Institute takes its rather unusual name from a highly questionable local legend.

According to stories, the site of MIST is where Roman soldiers once encountered a tribe called the *Alces Volans* — the **Flying Moose** — whose warriors wore enormous antlered helmets into battle.

Emerging through the morning mist, they allegedly frightened the Romans into retreat. Historians have found absolutely no convincing evidence that any of this happened.

Naturally, the Institute adopted the name anyway.

## Page 5 — The Glory Years

*INT-A · 2 of 6*

As High-Performance Computing evolved, so did MIST.

Its research programmes increasingly relied on parallel computing, specialist software and large-scale data processing. Researchers worked closely with systems specialists to make the most of the institute's available resources.

MIST became particularly proud of its ability to combine scientific expertise with computational innovation.

Its annual research symposium was reportedly a highlight of the institutional calendar, although surviving photographs suggest that attendance at the celebratory buffet may have exceeded attendance at some of the technical presentations.

By the late 2010s, MIST had begun experimenting with AI-assisted scientific analysis, including a programme investigating machine learning to classify radio astronomy observations.

The programme attracted considerable interest within the institute and featured prominently in discussions about MIST's future.

### A Difficult Final Chapter

By 2021, MIST faced significant challenges.

Its computing infrastructure was ageing, site maintenance was becoming increasingly difficult, and the institute needed substantial investment to modernise its systems.

A major hardware renewal proposal was developed to demonstrate the importance of MIST's scientific work and the value of continued investment. The institute's AI-assisted astronomy programme was among the research activities highlighted in that proposal.

Despite considerable effort, MIST closed later that year.

Its computing systems were retired, research activities ended or moved elsewhere, and surviving scientific and administrative records were placed in archive storage. The final institutional newsletter described the closure as "the end of an era."

The systems administration team reportedly preferred "a scheduled shutdown of indefinite duration." Neither description was especially comforting.

## Page 6 — The People of MIST

*INT-A · 3 of 6*

*Selected profiles from the Historical Personnel Archive*

The following five individuals played prominent roles during the institute's final years.

### Alex Reed

**Research Director**

Alex Reed led MIST's scientific direction, major research commitments, and relationships with institutional stakeholders. A committed advocate for the institute, Alex worked to secure the investment needed to modernise MIST's ageing infrastructure.

Colleagues remember Alex's enthusiasm for the institute's future, particularly the belief that scientific excellence and ambitious computing infrastructure should go hand in hand.

**Known for:** Strategic presentations, institutional optimism and an impressive ability to turn a short meeting into a longer one.

### Dr Rowan Mercer

**AI Researcher**

Dr Rowan Mercer worked on MIST's AI-assisted astronomy programme, helping researchers apply machine-learning techniques to classify radio observations.

The programme aimed to distinguish potentially interesting signals from familiar interference sources, letting researchers prioritise observations for further investigation.

Rowan was a passionate advocate for AI's potential to support scientific discovery.

**Known for:** Enthusiasm for machine learning, detailed technical explanations and the phrase "The model suggests..."

### Morgan Ellis

**Systems Administrator**

Morgan Ellis maintained MIST's computing infrastructure, including its systems, equipment records and operational documentation.

With extensive experience supporting ageing hardware, Morgan understood the practical realities of keeping scientific computing services available under difficult circumstances.

## Page 7 — The People of MIST (continued)

*INT-A · 4 of 6*

Morgan's approach to systems administration was direct, thorough and not always appreciated by colleagues who preferred a more optimistic interpretation of hardware reliability.

**Known for:** Meticulous records, strong opinions about maintenance schedules and asking whether anyone had checked the logs.

### Dr Evelyn Vale

**Research Scientist**

Dr Evelyn Vale worked with scientific computing applications and specialist research software developed over several generations of MIST infrastructure.

Her work often involved computational methods that had evolved alongside the institute's systems.

Evelyn was particularly interested in the long-term value of scientific software and the challenges of maintaining research applications as computing technology changed.

**Known for:** Legacy code, unconventional working hours and insisting that old software wasn't necessarily obsolete.

### Declan Stone

**Research Programme Contributor**

Declan Stone helped communicate the achievements and wider significance of MIST's scientific programmes.

Working with researchers and institutional colleagues, Declan contributed to presentations and materials explaining why MIST's work mattered and why its computing infrastructure deserved continued support.

Declan remained connected to the wider HPC community following MIST's closure.

**Known for:** Enthusiastic presentations, making complicated research accessible and knowing seemingly everyone at a conference.

## Page 8 — MIST Control

*INT-A · 5 of 6*

### Keeping the Machines Alive. Whether They Like It or Not.

When MIST closed in 2021, most people assumed that was the end of the story.

Most people had clearly never met a computing enthusiast.

While the institute's research activities ended, a small community of former collaborators, technical specialists, and enthusiasts remained interested in preserving its computing heritage.

Over time, this informal group became known as **MIST Control**.

Much like volunteers who restore historic steam engines, preserve old railway equipment, or maintain vintage machinery, MIST Control believes understanding yesterday's technology is an important part of appreciating today's.

Their particular interest involves computers. Very large computers. Some of which are considerably less cooperative than steam engines.

### The Preservation Effort

MIST Control's activities have included:

- Preserving surviving technical and historical documentation.
- Cataloguing equipment and research records.
- Sharing knowledge about earlier generations of scientific computing.
- Refurbishing selected systems for educational and demonstration purposes.
- Explaining, occasionally at considerable length, why an apparently obsolete piece of equipment is actually quite interesting.

Not every piece of MIST equipment could be saved. Not every document has survived. And not every volunteer agrees on the correct way to maintain a historical computing system.

Nevertheless, the preservation effort has continued. MIST Control considers this a considerable achievement.

### The Volunteers

MIST Control is supported by a rotating collection of technical enthusiasts and volunteers.

Some have experience with High-Performance Computing. Others have backgrounds in research software, systems engineering or scientific outreach.

All share an interest in keeping the spirit of MIST alive.

## Page 9 — MIST Returns

*INT-A · 6 of 6*

They support the refurbished environment used in the CIUK 2026 Student Cluster Challenge. Should you require operational assistance, technical clarification or access to additional materials during the challenge, MIST Control will be available.

Please be patient if someone begins explaining how much more difficult everything was in 1978. They mean well.

### MIST Returns

**CIUK 2026 Student Cluster Challenge**

Five years after the institute's closure, selected MIST equipment has been refurbished and returned to service. With support from the HPC community and the efforts of MIST Control, Site 03 is ready to welcome a new generation of researchers and computing enthusiasts.

The CIUK 2026 Student Cluster Challenge offers students an opportunity to work with computing infrastructure tied to a rather unusual institutional history.

For participating teams, the challenge begins with a straightforward assignment:

**Bring the computing environment online, complete the initial calibration and demonstrate that the system is operating as expected.**

MIST Control has prepared the environment and recovered the relevant operational documentation.

The equipment has been checked. The instructions have been reviewed. The volunteers are delighted.

*Everything should be absolutely fine.*

**Moosebird Institute of Supercomputing and Technology**

*1978–2021*

**"The future of computing. Eventually."**

Prepared from surviving institutional records by MIST Control for CIUK 2026.

## Page 10 — Welcome from Site 03

*INT-A - 1 of 2*

### The Institute in 60 Seconds

For more than 40 years, the Moosebird Institute of Supercomputing and Technology (MIST) supported scientific research through high-performance computing.

MIST was renowned for ambitious research, dedicated staff and an impressive collection of computing equipment that occasionally required encouragement, persuasion or a firm tap on the side.

Its unofficial motto was *Heri functionavit* — "It worked yesterday."

By 2021, the institute's ageing infrastructure required substantial investment. A major renewal proposal highlighted MIST's scientific achievements, including its work in AI-assisted radio astronomy.

Unfortunately, the proposal was unsuccessful.

MIST closed later that year. Its equipment was retired, its research records archived, and the building keys were, presumably, returned.

**That should have been the end of it... *But you know how these things go.***

### Enter MIST Control

Five years later, a small group of dedicated computing enthusiasts has brought some of Site 03's equipment back into operation for the CIUK 2026 Student Cluster Challenge.

Known collectively as **MIST Control**, these volunteers believe that historic computing infrastructure deserves to be preserved, understood and, wherever possible, switched on.

Their enthusiasm is considerable. Their confidence in the equipment is reassuring.

*Mostly.*

MIST Control will be available throughout today's challenge to provide operational assistance, distribute materials and help keep Site 03 running.

## Page 11 — Five Names Worth Knowing

*Header: CAL. Footer: INT-A - 2 of 2.*

The surviving historical records identify five people who played important roles during MIST's final years:

| Name | Former role |
| --- | --- |
| Alex Reed | Research Director |
| Dr Rowan Mercer | AI Researcher |
| Morgan Ellis | Systems Administrator |
| Dr Evelyn Vale | Research Scientist |
| Declan Stone | Research Programme Contributor |

You'll find more about these individuals in the accompanying **A History of MIST**.

### Your First Assignment

Your team has been given access to a refurbished HPC environment.

Your initial task is straightforward: complete the standard Site 03 calibration procedure, confirm that the system is functioning and examine the resulting observation.

Work together, follow the technical instructions and keep a record of your findings.

If you need assistance, contact MIST Control. The equipment has been checked. The documentation has been recovered. MIST Control is optimistic.

**What could possibly go wrong?**
