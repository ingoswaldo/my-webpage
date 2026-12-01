export const caseStudies = [
  {
    name: 'CurbsideSOS',
    label: '01 / Performance · Team delivery',
    summary: 'Making large provider service areas practical to display on an interactive map.',
    role: 'Backend Developer',
    stack: 'Ruby on Rails · Vue · Monolith',
    team: '6–10 people · Scrum · Jira · two-week goals',
    challenge:
      'Providers defined their operating areas with thousands of map points. Drawing all of them at once slowed the map and could freeze the browser.',
    work:
      'As a team, we changed the map rendering to draw the area at a specific zoom level, reducing the amount of detail processed at once.',
    workLabel: 'How we solved it',
    result:
      'The map became faster and the browser no longer blocked while rendering the full set of points.',
    tags: ['Ruby on Rails', 'Vue', 'Map performance', 'Jira', 'Scrum'],
    image: 'curbsidesos.png',
    imageAlt: 'CurbsideSOS service area map',
  },
  {
    name: 'Omaflow',
    label: '02 / API modernization · Auditability',
    summary: 'Modernizing a commerce API behind an automated, configurable order workflow.',
    role: 'Backend Developer',
    stack: 'Laravel API · React frontend',
    integrations: 'Magento · VTEX · GoSocket · Blue Express · Envíame · Reverso',
    challenge:
      'Omaflow connected customer stores to electronic invoicing, delivery, and returns. When clients configured these integrations, the sales process could run automatically. The legacy API needed a clearer structure, and the team needed to tell whether order changes came from a user or an automated process.',
    work:
      'I refactored the Laravel API toward a service pattern and added tests. For the audit trail, we recorded who changed what and whether the change came from a user or an automated process. To avoid putting that audit workload on the main application database, we stored the audit data in Elasticsearch.',
    workLabel: 'What I did',
    result:
      'The API gained a more structured foundation with test coverage, while the audit trail made the origin of order changes traceable without storing those records in the transactional database.',
    tags: ['Laravel', 'Service pattern', 'Automated integrations', 'Testing', 'Elasticsearch'],
    image: 'omaflow.png',
    imageAlt: 'Omaflow commerce operations dashboard',
    reverse: true,
  },
]
