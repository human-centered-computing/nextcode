package main

import (
	"context"
	"encoding/json"
	"flag"
	"github.com/human-centered-computing/NextLedger/app/api"
	"log"
	"os"
	"os/signal"
	"strings"
	"syscall"
)

func main() {
	home := flag.String("home", "/node", "node home")
	rpc := flag.String("rpc", "http://127.0.0.1:26657", "private local RPC")
	listen := flag.String("listen", "0.0.0.0:8080", "API address")
	flag.Parse()
	b, err := os.ReadFile(*home + "/config/genesis.json")
	if err != nil {
		log.Fatal(err)
	}
	var g struct {
		Chain string `json:"chain_id"`
	}
	if err = json.Unmarshal(b, &g); err != nil {
		log.Fatal(err)
	}
	token, err := os.ReadFile(*home + "/config/api.token")
	if err != nil {
		log.Fatal(err)
	}
	peers := strings.Split(os.Getenv("LEDGER_RPC_PEERS"), ",")
	if peers[0] == "" {
		peers = []string{*rpc}
	}
	s, err := api.Open(*home+"/queue", strings.TrimSpace(string(token)), g.Chain, *rpc, peers)
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer cancel()
	if err = api.Serve(ctx, s, *listen); err != nil {
		log.Fatal(err)
	}
}
