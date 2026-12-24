def emi(principal, annual_rate, months):
    r=annual_rate/12
    return principal/months if r==0 else principal*r*(1+r)**months/((1+r)**months-1)
def schedule(principal, annual_rate, months):
    r, pay, bal, rows = annual_rate/12, emi(principal,annual_rate,months), principal, []
    for m in range(1, months+1):
        interest=bal*r; principal_paid=min(pay-interest, bal); bal-=principal_paid
        rows.append((m,pay,interest,principal_paid,max(bal,0.0)))
    return rows
def main():
    rows=schedule(500000,0.09,60)
    print(f"Monthly EMI: Rs {rows[0][1]:,.2f}")
    for row in rows[:3]+rows[-2:]:
        print(f"Month {row[0]:2}: pay {row[1]:,.2f} interest {row[2]:,.2f} principal {row[3]:,.2f} balance {row[4]:,.2f}")
    print(f"Total interest: Rs {sum(r[2] for r in rows):,.2f}")
    assert abs(rows[-1][4])<1.0
    assert abs(sum(r[3] for r in rows)-500000)<1.0
    assert abs(emi(120000,0,12)-10000)<1e-9
if __name__=="__main__": main()
