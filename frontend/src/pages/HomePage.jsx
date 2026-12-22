import { useState } from 'react'
import { logout } from '../api.jsx'

const RFP_ITEMS = [
    { id: 'rfp-1', title: 'Summit Health — Patient Engagement Campaign', client: 'Summit Health', industry: 'Healthcare', reference: 'T-1052', workspace: 'Brief', status: 'Pending', reviewCount: 0 },
    { id: 'rfp-2', title: 'Northwind Health — Care Navigation App', client: 'Northwind Health', industry: 'Healthcare', reference: 'T-1051', workspace: 'Workspace', status: 'Pending', reviewCount: 1 },
    { id: 'rfp-3', title: 'Riverside Medical — Brand Refresh', client: 'Riverside Medical', industry: 'Healthcare', reference: 'T-1050', workspace: 'Workspace', status: 'Pending', reviewCount: 0 },
    { id: 'rfp-4', title: 'Cedar Wellness — Patient Engagement RFP', client: 'Cedar Wellness', industry: 'Healthcare', reference: 'T-1049', workspace: 'Workspace', status: 'Pending', reviewCount: 1 },
    { id: 'rfp-5', title: 'Brookfield Pediatrics — Patient Acquisition', client: 'Brookfield Pediatrics', industry: 'Healthcare', reference: 'T-1048', workspace: 'Workspace', status: 'Pending', reviewCount: 1 },
    { id: 'rfp-6', title: 'Granite Bank — Mobile Onboarding', client: 'Granite Bank', industry: 'Finance', reference: 'T-1046', workspace: 'Workspace', status: 'Pending', reviewCount: 0 },
    { id: 'rfp-7', title: 'Meadowbrook Clinics — Member Portal', client: 'Meadowbrook Clinics', industry: 'Healthcare', reference: 'T-1045', workspace: 'Workspace', status: 'Pending', reviewCount: 0 },
    { id: 'rfp-8', title: 'Meridian Clinics — Brand Refresh', client: 'Meridian Clinics', industry: 'Healthcare', reference: 'T-1040', workspace: 'Closed', status: 'Done', outcome: 'Lost', reviewCount: 0 },
    { id: 'rfp-9', title: 'Harborview Health — Member Portal Relaunch', client: 'Harborview Health', industry: 'Healthcare', reference: 'T-1031', workspace: 'Closed', status: 'Done', outcome: 'Won', reviewCount: 0 },
    { id: 'rfp-10', title: 'Lakeside Pediatrics — Family Portal', client: 'Lakeside Pediatrics', industry: 'Healthcare', reference: 'T-1028', workspace: 'Closed', status: 'Done', outcome: 'Won', reviewCount: 0 },
    { id: 'rfp-11', title: 'Veritas Dental — Brand System', client: 'Veritas Dental', industry: 'Healthcare', reference: 'T-1025', workspace: 'Closed', status: 'Done', outcome: 'Lost', reviewCount: 0 },
    { id: 'rfp-12', title: 'Orchard Health — Telehealth Launch', client: 'Orchard Health', industry: 'Healthcare', reference: 'T-1019', workspace: 'Closed', status: 'Done', outcome: 'Won', reviewCount: 0 },
    { id: 'rfp-13', title: 'BlueCross Mid-Atlantic — Member Comms', client: 'BlueCross Mid-Atlantic', industry: 'Payer', reference: 'T-1014', workspace: 'Closed', status: 'Done', outcome: 'Won', reviewCount: 1 },
    { id: 'rfp-14', title: 'Pinecrest Pharmacy — Loyalty Program', client: 'Pinecrest Pharmacy', industry: 'Retail health', reference: 'T-1009', workspace: 'Closed', status: 'Done', outcome: 'Lost', reviewCount: 0 },
]

    
const ITEMS_PER_PAGE = 6
const HOME_SECTIONS = [
    { id: 'rfps', title: 'RFPs' },
    { id: 'brain', title: 'Brain' },
    { id: 'files', title: 'Files' },
    { id: 'agents', title: 'Agents' },
]

function HomePage(){
    const [activeSection, setActiveSection] = useState('rfps')
    const [activeFilter, setActiveFilter] = useState('all')
    const [searchQuery, setSearchQuery] = useState('')
    const [currentPage, setCurrentPage] = useState(1)
    const normalizedQuery = searchQuery.trim().toLowerCase()

    const filteredItems = RFP_ITEMS.filter((item) => {
        const matchesFilter = activeFilter === 'all'
            || item.status.toLowerCase() === activeFilter
        const matchesSearch = [
            item.title,
            item.client,
            item.industry,
            item.reference,
            item.workspace,
            item.status,
            item.outcome ?? '',
        ].join(' ').toLowerCase().includes(normalizedQuery)

        return matchesFilter && matchesSearch
    })
    const pageCount = Math.max(1, Math.ceil(filteredItems.length / ITEMS_PER_PAGE))
    const visibleItems = filteredItems.slice(
        (currentPage - 1) * ITEMS_PER_PAGE,
        currentPage * ITEMS_PER_PAGE,
    )
    const counts = {
        all: RFP_ITEMS.length,
        pending: RFP_ITEMS.filter((item) => item.status === 'Pending').length,
        done: RFP_ITEMS.filter((item) => item.status === 'Done').length,
    }
    const activeSectionTitle = activeSection === 'new-rfp'
        ? 'New RFP'
        : HOME_SECTIONS.find((section) => section.id === activeSection)?.title ?? 'Page'

    return (
        <main>
            <div className="top glass">
                <a
                    className="logo"
                    href="#rfps"
                    onClick={(event) => {
                        event.preventDefault()
                        setActiveSection('rfps')
                    }}
                >
                    signal
                    <b>
                        78
                    </b>
                </a>
                <nav className="nav" data-testid="home-navbar">
                    {HOME_SECTIONS.map((section) => (
                        <a
                            className={activeSection === section.id ? 'on' : ''}
                            href={`#${section.id}`}
                            key={section.id}
                            onClick={(event) => {
                                event.preventDefault()
                                setActiveSection(section.id)
                            }}
                            data-testid='navbar-items'
                        >
                            {section.title}
                        </a>
                    ))}
                </nav>
                <div className="who">
                    <span>
                        Admin User
                    </span>
                    <button className="btn ghost small" data-act="logout" onClick={logout} type="button" data-testid='logout-btn'>
                        Log out
                    </button>
                </div>
            </div>
            {activeSection === 'rfps' ? (
                <>
                    <section className="card glass between">
                        <div>
                            <p className="eyebrow">
                                New-business
                            </p>
                            <h1 data-testid='home-heading'>
                                RFPs
                            </h1>
                            <p className="sub">
                                Every RFP your agency is working —
                                <b>{' '}Pending</b>{' '}ones are still in flight,
                                <b>{' '}Done</b>{' '}ones are closed Won/Lost.
                            </p>
                        </div>
                        <button className="btn" onClick={() => setActiveSection('new-rfp')} type="button" data-testid='new-rfp-home'>
                            + New RFP
                        </button>
                    </section>
                    <section className="list glass">
                <div className="between" style={{ padding: '18px 22px', borderBottom: '1px solid var(--line)' }}>
                    <div className="row">
                        <button
                            className={`pill ${activeFilter === 'all' ? 'on' : ''}`}
                            data-tab="all"
                            onClick={() => {
                                setActiveFilter('all')
                                setCurrentPage(1)
                            }}
                            type="button"
                        >
                            All
                            <span>{counts.all}</span>
                        </button>
                        <button
                            className={`pill ${activeFilter === 'pending' ? 'on' : ''}`}
                            data-tab="pending"
                            onClick={() => {
                                setActiveFilter('pending')
                                setCurrentPage(1)
                            }}
                            type="button"
                        >
                            Pending
                            <span>{counts.pending}</span>
                        </button>
                        <button
                            className={`pill ${activeFilter === 'done' ? 'on' : ''}`}
                            data-tab="done"
                            onClick={() => {
                                setActiveFilter('done')
                                setCurrentPage(1)
                            }}
                            type="button"
                        >
                            Done
                            <span>{counts.done}</span>
                        </button>
                    </div> 
                    <input
                        className="field"
                        id="search"
                        onChange={(event) => {
                            setSearchQuery(event.target.value)
                            setCurrentPage(1)
                        }}
                        placeholder="Search RFPs — client, industry, status…"
                        style={{ width: 'min(340px,100%)' }}
                        type="search"
                        value={searchQuery}
                    />
                </div>
            
                {visibleItems.length > 0 ? visibleItems.map((item) => (
                    <a className="item" href={`#${item.id}`} key={item.id}>
                        <div className="grow">
                            <p className="t">{item.title}</p>
                            <p className="s">
                                {item.client} · {item.industry} · {item.reference} · {item.workspace}
                            </p>
                        </div>
                        <div className="row">
                            <span className={`badge ${item.status === 'Done' ? 'b-teal' : 'b-amber'}`}>
                                <i />{item.status}
                            </span>
                            {item.outcome && (
                                <span className={`badge ${item.outcome === 'Won' ? 'b-teal' : 'b-red'}`}>
                                    {item.outcome}
                                </span>
                            )}
                            {item.reviewCount > 0 && (
                                <span className="badge b-red">{item.reviewCount} to review</span>
                            )}
                        </div>
                        <span className="open">Open →</span>
                    </a>
                )) : (
                    <p className="empty">No RFPs match your search.</p>
                )}
                <div className="pager">
                    <button
                        className="btn ghost small"
                        data-page="-1"
                        disabled={currentPage === 1}
                        onClick={() => setCurrentPage((page) => page - 1)}
                        type="button"
                    >
                        ← Prev
                    </button>
                    <span>Page {currentPage} of {pageCount}</span>
                    <button
                        className="btn ghost small"
                        data-page="1"
                        disabled={currentPage === pageCount}
                        onClick={() => setCurrentPage((page) => page + 1)}
                        type="button"
                    >
                        Next →
                    </button>
                </div> 
                    </section>
                    <p className="note">UI reference for the bootcamp tasks. Sample data is made up; nothing is saved.</p>
                </>
            ) : (
                <section className="dummy glass">
                    <p className="eyebrow">{activeSectionTitle}</p>
                    <h1>Coming soon</h1>
                    <p className="sub">The {activeSectionTitle} section is coming soon.</p>
                </section>
            )}
        </main>
    )
}

export default HomePage;

   